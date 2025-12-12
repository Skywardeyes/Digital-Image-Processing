import numpy as np
import cv2
import os
from matplotlib import pyplot as plt

# 定义函数：读取包含中文路径的图片（解决 OpenCV imread 不支持中文路径的问题）
def imread_chinese(img_path, flags=cv2.IMREAD_UNCHANGED):
    """
    读取包含中文路径的图片
    flags: cv2.IMREAD_COLOR, cv2.IMREAD_GRAYSCALE, cv2.IMREAD_UNCHANGED
    """
    img = cv2.imdecode(np.fromfile(img_path, dtype=np.uint8), flags)
    return img

# 使用脚本所在目录下的图片
script_dir = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(script_dir, "messi5.jpg")
img_path = os.path.normpath(img_path)

img = imread_chinese(img_path, cv2.IMREAD_GRAYSCALE)  # 0 表示灰度图

if img is None:
    raise FileNotFoundError(f"未找到图片: {img_path}")

plt.imshow(img, cmap='gray', interpolation='bicubic')
# 彩色图像使用 OpenCV 加载时是 BGR 模式。但是 Matplotlib 是 RGB 模式。所以彩色图像如果已经被OpenCV 读取，  它将不会被 Matplotlib 正 确显示。

plt.xticks([]), plt.yticks([])  # to hide tick values on X and Y axis
plt.show()
