##jpg压缩
import opencv 
img_path="exam.jpg"
img=cv2.imread(img_path)
cv2.imwrite("ret_80.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 80])
cv2.imwrite("ret_40.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 40])
cv2.imwrite("ret_10.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 10])
cv2.imwrite("ret_0.jpg, img, [cv2.IMWRITE_JPEG_QUALITY, 0])