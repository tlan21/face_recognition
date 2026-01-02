# Hệ Thống Nhận Diện Khuôn Mặt (Face Recognition System)

Hệ thống nhận diện khuôn mặt sử dụng thuật toán LBPH (Local Binary Patterns Histograms) và OpenCV.

## 📋 Yêu Cầu Hệ Thống

- Python 3.7 trở lên
- Webcam
- Windows/Linux/MacOS

## 🔧 Cài Đặt

### 1. Clone hoặc tải project về máy

### 2. Cài đặt các thư viện cần thiết

```bash
pip install opencv-python opencv-contrib-python numpy matplotlib
```

Hoặc nếu có file requirements.txt:
```bash
pip install -r requirements.txt
```

## 🚀 Hướng Dẫn Sử Dụng

### Bước 1: Thu thập dữ liệu khuôn mặt

```bash
python Image_camera/Image.py
```

**Hướng dẫn:**
- Nhập tên của bạn khi được yêu cầu
- Webcam sẽ mở, click chuột trái để chụp ảnh
- Chụp khoảng 70 ảnh với các góc độ và biểu cảm khác nhau
- Nhấn phím Enter hoặc đợi chụp đủ 71 ảnh để kết thúc
- Ảnh sẽ được lưu vào thư mục `dataset/tên_của_bạn/`

### Bước 2: Huấn luyện mô hình

```bash
python Model_algorithm/LBPH_SVM/LBPH_SVM_model.py
```

**Quá trình:**
- Đọc tất cả ảnh từ thư mục `dataset/`
- Phát hiện và cắt khuôn mặt
- Huấn luyện model LBPH
- Lưu model vào file `lbph_model.yml`

### Bước 3: Chạy nhận diện khuôn mặt

```bash
python main.py
```

**Sử dụng:**
- Webcam sẽ mở và tự động nhận diện khuôn mặt
- Hiển thị tên người và độ chính xác
- Nhấn phím **'q'** để thoát

## 📁 Cấu Trúc Thư Mục

```
Face_recognition_system/
├── dataset/                          # Chứa ảnh training
│   ├── Colin_Powell/
│   ├── George_W_Bush/
│   ├── Tony_Blair/
│   └── ...
├── haarcascades/                     # Cascade classifiers
│   └── haarcascade_frontalface_default.xml
├── Image_camera/
│   └── Image.py                      # Script chụp ảnh
├── Model_algorithm/
│   └── LBPH_SVM/
│       ├── Detect_face.py           # Phát hiện khuôn mặt
│       └── LBPH_SVM_model.py        # Train model
├── main.py                           # Nhận diện khuôn mặt realtime
├── lbph_model.yml                    # Model đã train
└── README.md
```

## 🎯 Các Tính Năng

- ✅ Thu thập dữ liệu khuôn mặt qua webcam
- ✅ Huấn luyện model với thuật toán LBPH
- ✅ Nhận diện khuôn mặt realtime
- ✅ Hiển thị tên và độ tin cậy
- ✅ Hỗ trợ nhiều người

## ⚙️ Thuật Toán

**LBPH (Local Binary Patterns Histograms):**
- Phương pháp nhận diện khuôn mặt hiệu quả
- Tốc độ nhanh, phù hợp với realtime
- Độ chính xác cao với lighting conditions khác nhau

**Haar Cascade:**
- Phát hiện khuôn mặt trong ảnh
- Pre-trained model từ OpenCV

## 📝 Lưu Ý

1. **Chất lượng ảnh training:**
   - Chụp ảnh với đủ ánh sáng
   - Nhiều góc độ và biểu cảm khác nhau
   - Tối thiểu 50-70 ảnh mỗi người

2. **Độ chính xác:**
   - Confidence < 100: Nhận diện thành công
   - Confidence càng thấp càng chính xác
   - Có thể điều chỉnh ngưỡng trong `main.py`

3. **Thêm người mới:**
   - Chạy lại Bước 1 với tên mới
   - Chạy lại Bước 2 để train lại model
   - Chạy Bước 3 để nhận diện

## 🐛 Xử Lý Lỗi

**Lỗi: "Webcam not found"**
- Kiểm tra webcam đã kết nối chưa
- Thử đổi `cv2.VideoCapture(0)` thành `cv2.VideoCapture(1)`

**Lỗi: "No module named cv2"**
```bash
pip install opencv-contrib-python
```

**Lỗi: "Face not found"**
- Đảm bảo khuôn mặt rõ ràng trong khung hình
- Kiểm tra ánh sáng đủ tốt

## 👨‍💻 Tác Giả

Face Recognition System - 2026

## 📄 License

MIT License
