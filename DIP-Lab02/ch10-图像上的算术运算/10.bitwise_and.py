# -*- coding: utf-8 -*-

import os
import cv2
import numpy as np

# 按位运算示例：将 logo 贴到左上角
# 注意：确保 data 目录下存在 messi5.jpg 与 opencv_logo.png

def load_image(path):
    # 使用 imdecode 支持中文路径
    img_array = np.fromfile(path, dtype=np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"无法读取图像: {path}")
    return img


if __name__ == "__main__":
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
    img1_path = os.path.join(base_dir, "messi5.jpg")
    img2_path = os.path.join(base_dir, "opencv_logo.png")

    img1 = load_image(img1_path)
    img2 = load_image(img2_path)

    # 获取图像尺寸
    rows1, cols1 = img1.shape[:2]
    rows2, cols2, channels2 = img2.shape
    
    # 确保 ROI 区域不超过 img1 的边界，如果 logo 太大则调整
    roi_rows = min(rows2, rows1)
    roi_cols = min(cols2, cols1)
    
    # 如果 logo 太大，需要调整 logo 大小
    if rows2 > rows1 or cols2 > cols1:
        scale = min(rows1 / rows2, cols1 / cols2)
        new_cols2 = int(cols2 * scale)
        new_rows2 = int(rows2 * scale)
        img2 = cv2.resize(img2, (new_cols2, new_rows2))
        rows2, cols2 = new_rows2, new_cols2
        roi_rows, roi_cols = rows2, cols2
    
    # ROI 大小与调整后的 logo 一致
    roi = img1[0:roi_rows, 0:roi_cols]

    # 生成掩膜与反掩膜（尺寸与调整后的 logo 一致）
    img2gray = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(img2gray, 10, 255, cv2.THRESH_BINARY)
    mask_inv = cv2.bitwise_not(mask)

    # 背景与前景（确保尺寸匹配）
    img1_bg = cv2.bitwise_and(roi, roi, mask=mask_inv)
    img2_fg = cv2.bitwise_and(img2, img2, mask=mask)

    # 合成并回写到原图
    dst = cv2.add(img1_bg, img2_fg)
    img1[0:roi_rows, 0:roi_cols] = dst

    cv2.imshow("mask", mask)
    cv2.imshow("mask_inv", mask_inv)
    cv2.imshow("res", img1)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# 左图为掩膜，中图为反掩膜，右图为叠加结果。
