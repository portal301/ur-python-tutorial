# 4_pickup_obb.py 와 같은 동작. 다른 점은 두 가지
#  1) 집을 블록 이름을 코드에 적지 않고, 실행한 뒤 키보드로 입력
#  2) SEND_SCRIPT = False 로 바꾸면 로봇 프로그램을 보내지 않음
#     (티치 펜던트에서 직접 짠 프로그램을 재생해서 쓸 때)
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import GRIPPER, PC_IP, ROBOT_IP, sendScriptFile

import pyrealsense2 as rs
import numpy as np
from ultralytics import YOLO
import asyncio


PORT_PRIMARY_CLIENT = 30001

server_ip = PC_IP
robot_ip = ROBOT_IP
script_path = f"scripts/pickup_{GRIPPER}.script"   # 그리퍼 설정: python ur_config.py rg2ft (또는 2fg7)
weight_path = "weights/obb/weights_obb_v3_x.pt"
SEND_SCRIPT = True   # False: 로봇 프로그램을 보내지 않음. 티치 펜던트에서 짠 프로그램을 쓸 때
obj_height = 0.045 # height offset for ring


async def handle_client(reader, writer):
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
                # 로봇에게 보내는 숫자 6개: 카메라에서 본 블록의 위치 X, Y, Z [m] 와 돌릴 각도 [rad]
                p_rel = [pos_3d[0], pos_3d[1], pos_3d[2], 0.0, 0.0, angle]
                float_string = "({})\n".format(','.join(f"{v:.6f}" for v in p_rel))
                print("send", float_string.strip())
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

    if SEND_SCRIPT:
        print("Sending script to the robot...")
        await asyncio.sleep(0.1)
        sendScriptFile(robot_ip, script_path, PORT_PRIMARY_CLIENT)
    else:
        print(f"로봇 프로그램을 보내지 않음. 티치 펜던트 프로그램에서 PC IP {host}, 포트 {port} 로 연결한 뒤 재생")

    async with server:
        await server.serve_forever()

def get_3d_position(x, y, depth_frame, intrinsics):
    depth = depth_frame.get_distance(x, y)
    if depth == 0:
        return None
    point = rs.rs2_deproject_pixel_to_point(intrinsics, [x, y], depth)
    return point  # [X, Y, Z] in meters


if __name__ == "__main__":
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
    try:
        pipeline.start(config)
    except RuntimeError as e:
        sys.exit(f"카메라를 켜지 못함: {e}\n확인할 것: USB 케이블, 카메라를 쓰는 다른 프로그램 (앞에서 띄운 camera 창)")

    align = rs.align(rs.stream.color)  # Depth-Color 정렬용

    try:
        print("촬영 중... (1초 후 프레임 캡처)")
        for _ in range(30):  # 1초 동안 밝기가 맞춰지기를 기다림
            frames = pipeline.wait_for_frames()
        aligned_frames = align.process(frames)
        color_frame = aligned_frames.get_color_frame()
        depth_frame = aligned_frames.get_depth_frame()
        print("촬영 완료")

        # numpy array 변환
        color_image = np.asanyarray(color_frame.get_data())

        # YOLO 탐지
        results = model(source=color_image)
        results[0].show()
        boxes = results[0].obb
        box_dict = {}

        # 같은 이름이 여러 개 보이면 점수가 가장 높은 것만 남김
        for i in range(len(boxes)):
            cls_id = int(boxes.cls[i].cpu().numpy())
            conf = float(boxes.conf[i].cpu().numpy())
            xywhr = boxes.xywhr[i].cpu().numpy()
            xyxy = boxes.xyxy[i].cpu().numpy()
            if cls_id not in box_dict or box_dict[cls_id]['conf'] < conf:
                box_dict[cls_id] = {'conf': conf, 'xywhr': xywhr, 'xyxy': xyxy}

        if not box_dict:
            sys.exit("블록이 하나도 보이지 않음. 블록을 카메라 아래로 옮기고 다시 실행")
        visible = {objects[i]: box_dict[i]['conf'] for i in box_dict}
        print("보이는 블록:", ", ".join(f"{name} ({conf:.2f})" for name, conf in visible.items()))

        # 집을 블록 이름을 키보드로 입력받기. 대문자와 소문자는 구분하지 않음
        lower_names = {name.lower(): name for name in objects}
        while True:
            try:
                text = input("집을 블록 이름 (끝내기: q): ").strip()
            except (EOFError, KeyboardInterrupt):      # Ctrl+C, Ctrl+Z 로 끝낼 때 오류 글이 나오지 않게
                sys.exit("\n끝냄")
            if text.lower() == "q":
                sys.exit("끝냄")
            TARGET = lower_names.get(text.lower())
            if TARGET is None:
                print(f"모델이 모르는 이름: {text}. 쓸 수 있는 이름: {objects}")
            elif TARGET not in visible:
                print(f"{TARGET} 블록이 보이지 않음. 보이는 블록: {list(visible)}")
            else:
                break

        box = box_dict[objects.index(TARGET)]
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
            sys.exit(f"{TARGET} 블록 가운데의 거리를 읽지 못함. 카메라와 블록 사이를 30 cm 넘게 띄우고 다시 실행")

        if TARGET == "ring":
            pos_3d[2] -= obj_height

        print(f"{TARGET} 중심의 3D 위치 (X, Y, Z): {np.round(pos_3d, 4)} [m], 각도 {np.degrees(angle):.1f}도")

    finally:
        pipeline.stop()

    try:
        asyncio.run(main(host=server_ip))
    except KeyboardInterrupt:
        print("\nServer is shutting down...")
