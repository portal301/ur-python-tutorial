# 준비 확인: 파이썬, 패키지, 카메라가 준비되었는지 한 번에 보기
# 실행 버튼(▶)을 누르고 아래쪽 터미널을 읽기. 고칠 곳 없음
#   [됨]만 나오면 준비 끝. [안 됨]이 있으면 그 줄에 적힌 대로 하고 다시 실행
import importlib
import sys

ready = True


def show(good, name, text):
    global ready
    ready = ready and good
    print(("[됨]    " if good else "[안 됨] ") + f"{name}: {text}")


print("확인하는 중. 10초쯤 걸림")

# ① 파이썬 버전. 세 패키지를 모두 설치할 수 있는 버전은 3.11 ~ 3.14
v = sys.version_info
show((3, 11) <= (v[0], v[1]) <= (3, 14), "파이썬",
     f"{v[0]}.{v[1]}.{v[2]}  (3.11 ~ 3.14이어야 함)")

# ② 패키지 세 개. 없으면 터미널에 pip install pyrealsense2 opencv-python ultralytics
for package, module in (("pyrealsense2", "pyrealsense2"),
                        ("opencv-python", "cv2"),
                        ("ultralytics", "ultralytics")):
    try:
        version = getattr(importlib.import_module(module), "__version__", "")
        show(True, package, f"설치됨 {version}")
    except Exception as e:
        show(False, package, f"불러오지 못함 ({e}). 터미널에 pip install {package}")

# ③ RealSense 카메라. 찾은 뒤 사진과 거리를 한 번 받아 봄
try:
    import pyrealsense2 as rs
    context = rs.context()
    cameras = list(context.query_devices())
    if not cameras:
        show(False, "카메라", "찾지 못함. USB 케이블을 뺐다가 다시 꽂기")
    for cam in cameras:
        name = cam.get_info(rs.camera_info.name)
        usb = "?"
        if cam.supports(rs.camera_info.usb_type_descriptor):
            usb = cam.get_info(rs.camera_info.usb_type_descriptor)
        if usb.startswith("3"):
            show(True, "카메라", f"{name}, USB {usb}")
        else:
            show(False, "카메라", f"{name}, USB {usb}. 노트북의 USB 3 단자(파란색 또는 SS 표시)에 꽂기")
    if cameras:
        config = rs.config()
        config.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 30)
        config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)
        pipe = rs.pipeline()
        pipe.start(config)
        try:
            frames = pipe.wait_for_frames(5000)
            got = bool(frames.get_color_frame()) and bool(frames.get_depth_frame())
        finally:
            pipe.stop()
        show(got, "사진과 거리", "받음" if got else "받지 못함. 케이블을 다시 꽂고 다시 실행")
except ImportError:
    show(False, "카메라", "pyrealsense2가 없어 확인하지 못함")
except Exception as e:
    show(False, "카메라", f"켜지 못함 ({e}). 카메라를 쓰는 다른 창을 닫고, 케이블을 다시 꽂기")

print()
print("준비 끝. 1_distance.py를 실행" if ready else "[안 됨] 줄을 해결한 뒤 다시 실행")
