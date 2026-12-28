import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import GRIPPER, PC_IP, ROBOT_IP, sendScriptFile

import asyncio
import socket
import struct

class Color:
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def print2(str, color=Color.YELLOW):
    print(color, str, Color.END)

PORT_PRIMARY_CLIENT = 30001
PORT_SECONDARY_CLIENT = 30002

server_ip = PC_IP
robot_ip = ROBOT_IP
script_path = f"scripts/socket_set_position3_{GRIPPER}.script"   # 그리퍼 설정: python ur_config.py rg2ft
if not os.path.exists(script_path):
    sys.exit(f"이 예제는 아직 {GRIPPER} 그리퍼용 스크립트가 없습니다. ({script_path})")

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

            if message == "current_pos":
                print("Received position data request")
                p_ = await handle_pos_data(reader)
                print2(f"p_: {p_}", Color.GREEN)
                q_ = await handle_pos_data(reader)
                print2(f"q_: {q_}", Color.GREEN)
            elif message == "req_data":
                print("Received data request")


                p_goal = [-0.3904, -0.5719, 0.4883, -1.9879, -1.8757, 0.6752] # meter, rad 최종 목적값 (POSE값= 선형값)
                p_rel = [0.0, 0.0, -0.15, 0.0, 0.0, 0.0] # meter, rad 오프셋 선형값 (툴좌표계 기준)
                q_ref = [1.5097, -1.3355, 1.1652, -2.9595, -1.5041, -0.1192] # rad 첫번째 이동 값을 라디안 관절값


                # 그리퍼 (RG2-FT): 접근 전에 벌리는 폭 [mm], 도착해서 잡는 폭 [mm], 잡는 힘 [N]
                # 잡는 폭은 물체보다 작게 넣습니다. 물체에 닿으면 그 자리에서 멈춥니다.
                open_width = 100.0
                grip_width = 20.0
                grip_force = 40.0

                arr = p_goal + p_rel + q_ref + [open_width, grip_width, grip_force] # 21 floats
                float_string = "({})\n".format(','.join(map(str, arr)))
                writer.write(float_string.encode())

                await writer.drain()

            # writer.write(data)  # Echo back the received message
            # await writer.drain()
    except asyncio.CancelledError:
        pass
    except ConnectionResetError:
        print(f"Connection with {addr} reset")
    finally:
        print(f"Connection with {addr} closed")
        writer.close()

async def handle_pos_data(reader):
    integers_data = []
    # Receive 24 bytes (6 integers = 6 * 4 bytes = 24 bytes) 
    data = await reader.readexactly(24)
    # Unpack the 6 short integers from the received data
    print("position data:", data)
    integers_data = struct.unpack('>iiiiii', data)
    actual_pos_data = [x/10000 for x in integers_data]

    return actual_pos_data

async def main(host='127.0.0.1', port=12345):
    server = await asyncio.start_server(handle_client, host, port)
    addr = server.sockets[0].getsockname()
    print(f"Server listening on {addr}")
    print("Sending script to the robot...")

    await asyncio.sleep(0.1)
    sendScriptFile(robot_ip, script_path, PORT_PRIMARY_CLIENT)

    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    try:
        asyncio.run(main(host=server_ip))
    except KeyboardInterrupt:
        print("\nServer is shutting down...")
