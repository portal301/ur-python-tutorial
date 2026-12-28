# 카메라에서 사진과 거리를 읽는 코드. 1_distance, 2_color, 3_yolo가 함께 사용. 고칠 곳 없음
import cv2
import numpy as np


class Camera:
    def __init__(self, source=""):
        """source: ""이면 RealSense 카메라, 녹화 파일(.bag)이나 사진 이름이면 그 파일을 사용"""
        self.photo = self.depth = None
        self.scale = 1
        if source and not source.endswith(".bag"):
            self.photo = cv2.imread(source)
            if self.photo is None:
                raise SystemExit(f"사진을 찾지 못함: {source}")
            return
        import pyrealsense2 as rs
        config = rs.config()
        if source:
            config.enable_device_from_file(source)
        else:
            config.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 30)
            config.enable_stream(rs.stream.depth, 640, 480, rs.format.z16, 30)
        self.pipe = rs.pipeline()
        try:
            profile = self.pipe.start(config)
        except RuntimeError as e:
            raise SystemExit(f"카메라를 켜지 못함: {e}\n확인할 것: USB 케이블, 카메라를 쓰는 다른 프로그램")
        self.rgb = profile.get_stream(rs.stream.color).format() == rs.format.rgb8
        self.align = rs.align(rs.stream.color)      # 거리 사진을 컬러 사진과 같은 위치로 맞춤

    def read(self):
        """컬러 사진 한 장"""
        if self.photo is not None:
            return self.photo.copy()
        frames = self.align.process(self.pipe.wait_for_frames())
        self.depth = frames.get_depth_frame()
        image = np.asanyarray(frames.get_color_frame().get_data()).copy()
        if self.rgb:
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        self.scale = max(1, image.shape[1] // 640)  # 큰 사진은 화면에 맞게 줄임
        return image[::self.scale, ::self.scale].copy()

    def distance(self, x, y):
        """사진의 (x, y)에 보이는 물체까지의 거리(m). 재지 못하면 0"""
        if self.depth is None:
            return 0
        return self.depth.get_distance(int(x) * self.scale, int(y) * self.scale)
