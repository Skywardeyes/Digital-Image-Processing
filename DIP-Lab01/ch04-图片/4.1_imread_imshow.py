# -*- coding: utf-8 -*-

import numpy as np
import cv2
import os

print(cv2.__version__)


# 定义函数：读取包含中文路径的图片（解决 OpenCV imread 不支持中文路径的问题）
def imread_chinese(img_path, flags=cv2.IMREAD_UNCHANGED):
    """
    读取包含中文路径的图片
    flags: cv2.IMREAD_COLOR, cv2.IMREAD_GRAYSCALE, cv2.IMREAD_UNCHANGED
    """
    img = cv2.imdecode(np.fromfile(img_path, dtype=np.uint8), flags)
    return img


# 使用脚本所在目录下的图片，避免工作目录不同导致找不到文件
script_dir = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(script_dir, "messi5.jpg")

# 确保路径编码正确
img_path = os.path.normpath(img_path)

# 使用自定义函数读取图片（支持中文路径）
# img = imread_chinese(img_path, cv2.IMREAD_COLOR)      # 读入彩色图像，忽略透明度
# img = imread_chinese(img_path, cv2.IMREAD_GRAYSCALE)  # 读入灰度图
img = imread_chinese(img_path, cv2.IMREAD_UNCHANGED)    # 包括 alpha 通道

if img is None:
    raise FileNotFoundError(f"未找到图片: {img_path}")

img = cv2.resize(img, (640, 480))

# img.I
# AttributeError: 'numpy.ndarray' object has no attribute 'I'

#
rows,cols,ch=img.shape
print('行/高:',rows,'列/宽:',cols,'通道:',ch)
#图像的宽对应的是列数, 高对应的是行数。

cv2.namedWindow('image', cv2.WINDOW_NORMAL)#可以调整窗口大小
# cv2.namedWindow('image', cv2.WINDOW_AUTOSIZE)#自动调整
# cv2.namedWindow('image', cv2.WINDOW_KEEPRATIO)#保持图片比例

# cv2.resizeWindow('image', 200, 200)  # 不起作用？

cv2.imshow('image', img)#窗口会自动调整为图像大小
# 在窗口上按任意键退出
cv2.waitKey(delay=0)#返回按键的 ASCII 码值

cv2.destroyAllWindows()

#
# cv2.imwrite('messigray.png', img)
