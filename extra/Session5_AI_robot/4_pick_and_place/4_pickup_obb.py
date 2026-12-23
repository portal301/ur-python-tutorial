import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import GRIPPER, PC_IP, ROBOT_IP, sendScriptFile

import pyrealsense2 as rs
import numpy as np
import cv2
from ultralytics import YOLO
import asyncio
import socket
import struct


PORT_PRIMARY_CLIENT = 30001
PORT_SECONDARY_CLIENT = 30002

server_ip = PC_IP
robot_ip = ROBOT_IP
script_path = f"scripts/pickup_{GRIPPER}.script"   # 그리퍼 설정: python ur_config.py rg2ft (또는 2fg7)
weight_path = "weights/obb/weights_obb_v3_x.pt"
obj_height = 0.045 # height offset for ring

async def handle_client(reader, writer):
    global pos_3d
    global angle
    addr = writer.get_extra_info('peername')
    print(f"Connected by {addr}")
    
    try:
        while True:
            data = await reader.read(1024)
            if not data:
                break
            message = data.decode('utf-8').rstrip()  # Remove trailing newline

            print(f"Received from {addr}: {message}")

            if message == "req_data":
                print("Received data request")
                p_rel = [pos_3d[0], pos_3d[1], pos_3d[2], 0.0, 0.0, angle]
                #TODO: numpy 호환안될 경우 아래와 같이 수정
                # p_rel = np.array([pos_3d[0], pos_3d[1], pos_3d[2], 0.0, 0.0, angle.cpu().numpy()])
                print("send", angle)
                p_cam = ([-0.015, -0.06, 0.0, 0.0, 0.0, 0.0])
                arr = p_rel#+p_cam
                print(arr)
                float_string = "({})\n".format(','.join(map(str, arr)))
                writer.write(float_string.encode())
            
    except asyncio.CancelledError:
        pass
    except ConnectionResetError:
        print(f"Connection with {addr} reset")

    finally:
        print(f"Connection with {addr} closed")
        writer.close()


async def main(host='0.0.0.0', port=12345):
    server = await asyncio.start_server(handle_client, host, port)
    addr = server.sockets[0].getsockname()
    print(f"Server listening on {addr}")
    print("Sending script to the robot...")

    await asyncio.sleep(0.1)
    sendScriptFile(robot_ip, script_path, PORT_PRIMARY_CLIENT)

    async with server:
        await server.serve_forever()

def get_3d_position(x, y, depth_frame, intrinsics):
    depth = depth_frame.get_distance(x, y)
    if depth == 0:
        return None
    point = rs.rs2_deproject_pixel_to_point(intrinsics, [x, y], depth)
    return point  # [X, Y, Z] in meters and [angle] in rad

if __name__ == "__main__":
    global pos_3d
    # YOLO 모델 로딩
    if os.path.getsize(weight_path) < 10000:      # Git LFS로 내려받지 않으면 작은 안내 파일만 있음
        sys.exit("모델 파일이 아직 내려받아지지 않았습니다. 터미널에서 git lfs install, git lfs pull 을 실행하세요.")
    model = YOLO(weight_path)
    # 사용할 객체 이름 목록 (모델에 저장된 이름을 그대로 사용)
    objects = [model.names[i] for i in range(len(model.names))]

    # RealSense 파이프라인 설정
    pipeline = rs.pipeline()
    config = rs.config()
    config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)
    config.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 30)
    pipeline.start(config)

    align = rs.align(rs.stream.color)  # Depth-Color 정렬용

    try:
        print("촬영 중... (1초 후 프레임 캡처)")
        for _ in range(5):  # warm-up
            frames = pipeline.wait_for_frames()
        aligned_frames = align.process(frames)
        color_frame = aligned_frames.get_color_frame()
        depth_frame = aligned_frames.get_depth_frame()
        print("촬영 완료")

        # numpy array 변환
        color_image = np.asanyarray(color_frame.get_data())

        # YOLO 탐지
        results = model(source=color_image)#, verbose=False)
        print(results[0])
        results[0].show()
        boxes = results[0].obb
        box_dict = {}

        for i in range(len(boxes)):
            cls_id = int(boxes.cls[i].cpu().numpy())
            conf = float(boxes.conf[i].cpu().numpy())
            xywhr = boxes.xywhr[i].cpu().numpy()
            xyxy = boxes.xyxy[i].cpu().numpy()
            if cls_id in box_dict:
                if box_dict[cls_id]['conf'] < conf:
                    box_dict[cls_id] = {'conf': conf, 'xywhr': xywhr, 'xyxy': xyxy}
            else:
                box_dict[cls_id] = {'conf': conf, 'xywhr': xywhr, 'xyxy': xyxy}

        # 사용자 입력
        print("감지된 클래스 목록:")
        for i in box_dict:
            print(f"- {objects[i]} ({box_dict[i]['conf']:.2f})")
        names_lower = [name.lower() for name in objects]   # 대소문자 구분 없이 비교
        target_name = input("찾고자 하는 객체 이름을 입력하세요: ").strip().lower()

        while target_name not in names_lower:
            print("지원되지 않는 객체입니다.")
            target_name = input("찾고자 하는 객체 이름을 입력하세요: ").strip().lower()

        cls_id = names_lower.index(target_name)
        if cls_id not in box_dict:
            print(f"{target_name} 감지되지 않음.")
            sys.exit()

        box = box_dict[cls_id]
        print(box['xywhr'])
        # 사각형은 90도마다 같은 모양이므로 가장 적게 돌리는 각도(-45~45도)를 사용
        angle = (float(box['xywhr'][4]) + np.pi/4) % (np.pi/2) - np.pi/4

        cx=box['xyxy'][0] + box['xyxy'][2]
        cy=box['xyxy'][1] + box['xyxy'][3]
        cx = int(cx/2)
        cy = int(cy/2)

        # 3D 위치 계산
        intrinsics = depth_frame.profile.as_video_stream_profile().intrinsics
        pos_3d = get_3d_position(cx, cy, depth_frame, intrinsics)

        if pos_3d is None:
            print("해당 위치의 Depth 정보 없음.")
            sys.exit()

        if target_name == "ring":
            pos_3d[2] -= obj_height

        print(f"{target_name} 중심의 3D 위치 (X, Y, Z): {np.round(pos_3d, 4)} [m]")
            


    finally:
        pipeline.stop()
    
    try:
        asyncio.run(main(host=server_ip))
    except KeyboardInterrupt:
        print("\nServer is shutting down...")

