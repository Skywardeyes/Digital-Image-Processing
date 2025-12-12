# -*- coding: utf-8 -*-
# @Time    : 2017/7/17 下午6:19
# @Author  : play4fun
# @File    : 鼠标左右键回调函数.py
# @Software: PyCharm

"""
鼠标左右键回调函数.py:
"""

import cv2
import numpy as np
import os

# 定义函数：读取包含中文路径的图片（解决 OpenCV imread 不支持中文路径的问题）
def imread_chinese(img_path, flags=cv2.IMREAD_UNCHANGED):
    """
    读取包含中文路径的图片
    flags: cv2.IMREAD_COLOR, cv2.IMREAD_GRAYSCALE, cv2.IMREAD_UNCHANGED
    """
    img = cv2.imdecode(np.fromfile(img_path, dtype=np.uint8), flags)
    return img

# 定义函数：保存包含中文路径的图片
def imwrite_chinese(img_path, img):
    """
    保存包含中文路径的图片
    """
    ext = os.path.splitext(img_path)[1]
    result, encoded_img = cv2.imencode(ext, img)
    if result:
        with open(img_path, mode='wb') as f:
            encoded_img.tofile(f)
        return True
    return False


def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(x, y)

    if event == cv2.EVENT_RBUTTONDOWN:
        red = img[y, x, 2]
        blue = img[y, x, 0]
        green = img[y, x, 1]
        print(red, green, blue)

        strRGB = str(red) + "," + str(green) + "," + str(blue)
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(img, strRGB, (x, y), font, 1, (255, 255, 255), 2)
        cv2.imshow('original', img)


# 尝试多个可能的图片路径
script_dir = os.path.dirname(os.path.abspath(__file__))
possible_paths = [
    os.path.join(script_dir, "..", "ch04-图片", "messi5.jpg"),
    os.path.join(script_dir, "messi5.jpg"),
    "../data/messi5.jpg"
]

img = None
img_path = None
for path in possible_paths:
    abs_path = os.path.abspath(path)
    abs_path = os.path.normpath(abs_path)
    img = imread_chinese(abs_path, cv2.IMREAD_COLOR)
    if img is not None:
        img_path = abs_path
        break

if img is None:
    raise FileNotFoundError(f"未找到图片，尝试过的路径: {possible_paths}")

cv2.imshow('original', img)

cv2.setMouseCallback("original", click_event)
cv2.waitKey(0)

# 保存图片（支持中文路径）
output_path = os.path.join(script_dir, "putText.jpg")
imwrite_chinese(output_path, img)

cv2.destroyAllWindows()
