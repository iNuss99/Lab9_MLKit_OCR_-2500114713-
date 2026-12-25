# VLSC Smart OCR Scanner (Lab 9)

Ứng dụng Android nhận diện chữ (OCR) thời gian thực sử dụng **Google ML Kit Text Recognition (bundled)** và **CameraX**.

## Mục đích
Ứng dụng cho phép người dùng đưa camera đến các tài liệu, thẻ sinh viên, hóa đơn,... để nhận diện văn bản tự động theo thời gian thực (On-device AI, không cần mạng).

## Tính năng chính
- **Nhận diện chữ thời gian thực (Real-time OCR)**: Sử dụng CameraX `ImageAnalysis` kết hợp ML Kit Text Recognition.
- **Tối ưu chống nhảy chữ (Stability Filter)**: Kết quả chỉ được hiển thị khi văn bản trùng khớp ổn định qua 3 khung hình liên tiếp.
- **Throttle 1000 ms**: Tiết kiệm tài nguyên CPU và pin bằng cách bỏ qua các khung hình chưa đủ 1000 ms.
- **Tạm dừng / Tiếp tục quét**: Giúp chốt văn bản khi cần thiết.
- **Quét 1 lần (`Single Scan`)**: Nhận diện đúng 1 khung hình rồi tự động tạm dừng để chốt văn bản nhanh chóng.
- **Sao chép văn bản**: Nút sao chép kết quả nhận diện vào Clipboard thiết bị.
- **Cấu hình phân tích 1080p**: Sử dụng `ResolutionSelector` 1920x1080 tối ưu độ nét dấu tiếng Việt.
- ảnh 1: 
- ![scan_live.png](screenshots/scan_live.png)
- ảnh 2:
- ![scan_one_shot.png](screenshots/scan_one_shot.png)
- ## Cấu trúc mã nguồn
```text
app/src/main/
├── AndroidManifest.xml
├── java/vn/edu/vlsc/lab9/
│   ├── MainActivity.kt        # Đăng ký CameraX, xin quyền CAMERA, quản lý UI & sự kiện 3 nút
│   ├── OcrViewModel.kt        # Quản lý StateFlow, xử lý thuật toán chống nhảy chữ & Quét 1 lần
│   ├── OcrAnalyzer.kt         # Analyzer nhận ImageProxy, tích hợp Throttle 1000ms và đóng khung đúng cách
│   └── OcrRepository.kt       # Bọc client ML Kit TextRecognizer
└── res/
    ├── layout/activity_main.xml
    └── values/
        ├── strings.xml
        └── themes.xml
```

## Môi trường & Thư viện
- AGP: 9.4.1 / Compile SDK: 37 / Min SDK: 24
- Kotlin, ViewBinding, Material 3, MVVM Architecture
- CameraX 1.6.2 & ML Kit Text Recognition 16.0.1 (Bundled)

## Giới hạn đã biết
- Mô hình Latin bundled của ML Kit chưa được tối ưu cho ký tự dấu chồng phức tạp của tiếng Việt, các ký tự có thể bị nhầm lẫn trong môi trường ánh sáng yếu hoặc chữ nhỏ.
