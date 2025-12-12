# -*- coding: utf-8 -*-
import cv2
import numpy as np
import os

# 学习图像上的算术运算 加法 减法 位运算等

# 你可以使用函数 cv2.add() 将两幅图像进行加法运算 当然也可以直接使 用 numpy ，
# res=img1+img
# 两幅图像的大小 类型必须一致 ，或者第二个 图像可以使一个简单的标量值。


x = np.uint8([250])
y = np.uint8([10])
print(cv2.add(x, y))  # 250+10 = 260 => 255
# [[255]]
print(x + y)  # 250+10=260%256=4
# [4]


def load_image(path):
    """加载图像，支持中文路径"""
    img_array = np.fromfile(path, dtype=np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"无法读取图像: {path}")
    return img


# 图像混合
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
img1_path = os.path.join(base_dir, "apple.jpg")
img2_path = os.path.join(base_dir, "baboon.jpg")

# 如果 apple.jpg 和 baboon.jpg 不存在，尝试使用其他图像
if not os.path.exists(img1_path):
    img1_path = os.path.join(base_dir, "messi5.jpg")
if not os.path.exists(img2_path):
    img2_path = os.path.join(base_dir, "opencv_logo.png")

img1 = load_image(img1_path)
img2 = load_image(img2_path)

# 检查图像尺寸，如果不匹配则调整 img2 的大小
h1, w1 = img1.shape[:2]
h2, w2 = img2.shape[:2]

if h1 != h2 or w1 != w2:
    print(f"图像尺寸不匹配: img1={h1}x{w1}, img2={h2}x{w2}")
    print("调整 img2 的尺寸以匹配 img1...")
    img2 = cv2.resize(img2, (w1, h1))

dst = cv2.addWeighted(img1, 0.7, img2, 0.3, 0)  # 第一幅图的权重是 0.7 第二幅图的权重是 0.3

cv2.imshow('dst', dst)
cv2.waitKey(0)
cv2.destroyAllWindows()
