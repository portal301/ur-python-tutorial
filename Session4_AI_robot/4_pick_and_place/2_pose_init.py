import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import PC_IP, ROBOT_IP, sendScriptFile

import asyncio
import socket
import struct
from math import pi
import pyrealsense2 as rs
import numpy as np
import cv2

PORT_PRIMARY_CLIENT = 30001
PORT_SECONDARY_CLIENT = 30002

#TODO: 로봇 및 컴퓨터 ip 설정
server_ip = PC_IP
robot_ip = ROBOT_IP
script_path = "scripts/pose_init.script"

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

            if message == "initialize":
                print("Received initialization request")
                #TODO: 로봇의 초기 위치(관절값) 조정
                p_init = [-90.000/180*pi, -100.000/180*pi, 70.000/180*pi, -60.000/180*pi, -90.000/180*pi, 0.000] # 로봇의 초기 joint state
                # p_init = [90.000/180*pi, -90.000/180*pi, 90.000/180*pi, -90.000/180*pi, -90.000/180*pi, 0.000]
                float_string = "({})\n".format(','.join(map(str, p_init)))
                writer.write(float_string.encode())
                await writer.drain()

    except asyncio.CancelledError:
        pass
    except ConnectionResetError:
        print(f"Connection with {addr} reset")
    # except Exception as e:
    #     print("Error:", e)
    finally:
        print(f"Connection with {addr} closed")
        writer.close()
        # await writer.wait_closed()

async def main(host='0.0.0.0', port=12345):
    server = await asyncio.start_server(handle_client, host, port)
    addr = server.sockets[0].getsockname()
    print(f"Server listening on {addr}")
    print("Sending script to the robot...")

    await asyncio.sleep(0.1)
    sendScriptFile(robot_ip, script_path, PORT_PRIMARY_CLIENT)
    #camera_task = asyncio.create_task(update_camera())

    async with server:
        await server.serve_forever()
        #await camera_task

if __name__ == "__main__":
    try:
        asyncio.run(main(host=server_ip))
    except KeyboardInterrupt:
        print("\nServer is shutting down...")
