# make a socket client connecting to this PC, port 12345
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import PC_IP

import asyncio

async def main():
    reader, writer = await asyncio.open_connection(PC_IP, 12345)

    # send initialization message
    writer.write(b"initialize\n")
    await writer.drain()

    try:
        data = await reader.read(1024)
        print(f"Received: {data.decode()}")
    except asyncio.CancelledError:
        pass
    finally:
        writer.close()
        await writer.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())
