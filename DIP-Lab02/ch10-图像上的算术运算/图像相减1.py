# -*- coding: utf-8 -*-
# @Time    : 2017/7/21 上午10:48
# @Author  : play4fun
# @File    : 图像相减1.py
# @Software: PyCharm

"""
图像相减1.py:
"""

import os
import cv2
import numpy as np


def load_gray(path):
    """支持中文路径的灰度读取，若失败抛出清晰错误。"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"找不到文件: {path}")
    data = np.fromfile(path, dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"无法读取图像: {path}")
    return img

# 资源路径（优先当前脚本目录，如果有 data 目录也可放入 data）
base_dir = os.path.dirname(__file__)
img1_path = os.path.join(base_dir, 'subtract1.jpg')
img2_path = os.path.join(base_dir, 'subtract2.jpg')

img1 = load_gray(img1_path)  # 灰度图
img2 = load_gray(img2_path)  # 灰度图

cv2.imshow('subtract1',img1)
cv2.imshow('subtract2',img2)

#
st=img2-img1
# st=img1-img2#相反
cv2.imshow('after subtract',st)

#效果好一点
# ret,threshold=cv2.threshold(st,0, 127, cv2.THRESH_BINARY)
ret,threshold=cv2.threshold(st, 50,255, cv2.THRESH_BINARY)
cv2.imshow('after threshold', threshold)


cv2.waitKey(0)