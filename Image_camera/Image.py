import cv2
import os

# Biến global
cap = cv2.VideoCapture(0)
i = 0
my_name = ""

def capture_image(event, x, y, flags, param):
    global i, my_name
    if event == cv2.EVENT_LBUTTONDOWN:
        ret, frame = cap.read()
        if ret:
            cv2.imshow("Capture Photo", frame)
            cv2.imwrite("dataset/%s/%s_%04d.jpg" % (my_name, my_name, i), frame)
            i += 1
            print(f"Đã chụp ảnh {i}")

def take_image():
    global i, my_name
    my_name = input("Nhập tên của bạn: ")
    os.makedirs(os.path.join("dataset", my_name), exist_ok=True)

    i = len(os.listdir(os.path.join("dataset", my_name)))

    cv2.namedWindow("Capture Photo")
    cv2.setMouseCallback("Capture Photo", capture_image)

    print("Click chuột để chụp ảnh, nhấn Enter để kết thúc")
    
    while cap.isOpened():
        ret, frame = cap.read()

        if ret:
            cv2.imshow("Capture Photo", frame)
        
            if cv2.waitKey(100) == 13 or i >= 71:
                break
        
    cap.release()
    cv2.destroyAllWindows()
    print(f"Hoàn thành! Đã chụp {i} ảnh.")

# Chạy chương trình
if __name__ == "__main__":
    take_image()

