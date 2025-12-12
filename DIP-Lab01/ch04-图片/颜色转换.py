# -*- coding: utf-8 -*-
# @Time    : 2018/1/20 17:15
# @Author  : play4fun
# @File    : 颜色转换.py
# @Software: PyCharm

"""
颜色转换.py:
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

# 使用脚本所在目录下的图片
script_dir = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(script_dir, "messi5.jpg")
img_path = os.path.normpath(img_path)

img = imread_chinese(img_path, cv2.IMREAD_UNCHANGED)

if img is None:
    raise FileNotFoundError(f"未找到图片: {img_path}")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


temp = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)#灰色转RGB

cv2.imshow('image', temp)

cv2.waitKey(delay=0)#返回按键的 ASCII 码值

cv2.destroyAllWindows()