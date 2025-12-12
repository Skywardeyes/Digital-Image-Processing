import numpy as np
import cv2
import os


def imread_chinese(path, flags=cv2.IMREAD_UNCHANGED):
    """兼容中文路径的读取方式"""
    return cv2.imdecode(np.fromfile(path, dtype=np.uint8), flags)


script_dir = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.normpath(os.path.join(script_dir, "messi5.jpg"))

img = imread_chinese(img_path, cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError(f"未找到图片: {img_path}")

cv2.imshow('image', img)

k = cv2.waitKey(0)
if k == 27:  # wait for ESC key to exit
    cv2.destroyAllWindows()
elif k == ord('s'):  # wait for 's' key to save and exit
    cv2.imwrite('messigray.png', img)
    cv2.destroyAllWindows()
