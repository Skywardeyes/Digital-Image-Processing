import numpy as np
import cv2
import os

# 选用本目录下的视频文件，避免路径问题（优先使用示例视频）
script_dir = os.path.dirname(os.path.abspath(__file__))
candidate_files = [
    "Minions_banana.mp4",   # 示例视频（已提供）
    "output.avi",           # 可能由其它脚本生成
    "../data/vtest.avi"     # 原示例路径
]

video_path = None
for name in candidate_files:
    p = os.path.normpath(os.path.join(script_dir, name))
    if os.path.exists(p):
        video_path = p
        break

if video_path is None:
    raise FileNotFoundError("未找到可播放的视频文件，请将视频放在 ch05-视频 目录下")

cap = cv2.VideoCapture(video_path)


# 帧率
fps = cap.get(cv2.CAP_PROP_FPS)  # 25.0
print("Frames per second using video.get(cv2.CAP_PROP_FPS) : {0}".format(fps))
# 总共有多少帧
num_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
print('共有', num_frames, '帧')
#
frame_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
frame_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
print('高：', frame_height, '宽：', frame_width)

FRAME_NOW = cap.get(cv2.CAP_PROP_POS_FRAMES)  # 第0帧
print('当前帧数', FRAME_NOW)  # 当前帧数 0.0

# 读取指定帧,对视频文件才有效，对摄像头无效？？
frame_no = 121
cap.set(1, frame_no)  # Where frame_no is the frame you want
ret, frame = cap.read()  # Read the frame
if not ret:
    raise RuntimeError(f"无法读取第 {frame_no} 帧，请检查视频文件: {video_path}")
cv2.imshow('frame_no'+str(frame_no), frame)

FRAME_NOW = cap.get(cv2.CAP_PROP_POS_FRAMES)
print('当前帧数', FRAME_NOW)  # 当前帧数 122.0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("读取结束或失败，退出播放。")
        break
    FRAME_NOW = cap.get(cv2.CAP_PROP_POS_FRAMES)  # 当前帧数
    print('当前帧数', FRAME_NOW)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow('frame', gray)
    key = cv2.waitKey(1)
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
