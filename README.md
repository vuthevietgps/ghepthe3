# Ứng dụng Tự động Thao tác Trình duyệt

Ứng dụng desktop Python tự động đăng nhập nhiều tài khoản, tải ảnh và ghép ảnh vào tờ A4.

## Tính năng

- ✅ Giao diện desktop thân thiện với PyQt5
- ✅ Tự động mở nhiều trình duyệt cho nhiều tài khoản
- ✅ Tự động đăng nhập tài khoản trên website chungchitaphuan.vn
- ✅ Tự động tải ảnh từ popup
- ✅ Ghép ảnh vào layout 2 cột x 4 hàng trên tờ A4
- ✅ Xuất file PDF hoặc PNG với margin 4mm
- ✅ Tổ chức code theo mô hình MVC

## Cấu trúc dự án

```
ghepthe3/
├── src/
│   ├── models/           # Data models
│   │   └── account_model.py
│   ├── views/            # UI components
│   │   └── main_window.py
│   ├── controllers/      # Business logic
│   │   └── main_controller.py
│   └── services/         # External services
│       ├── browser_automation.py
│       └── image_merger.py
├── downloads/            # Thư mục ảnh tải về (tự tạo theo ngày)
├── output/              # Thư mục file xuất ra
├── requirements.txt     # Dependencies
├── main.py             # Entry point
└── README.md           # Hướng dẫn
```

## Cài đặt

1. **Cài đặt Python 3.8+**

2. **Cài đặt dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Cài đặt ChromeDriver (tự động):**
   - Ứng dụng sẽ tự động tải ChromeDriver phù hợp

## Sử dụng

1. **Chạy ứng dụng:**
   ```bash
   python main.py
   ```

2. **Nhập danh sách tài khoản:**
   - Mỗi dòng một tài khoản
   - Ví dụ:
     ```
     taikhoan1
     taikhoan2
     taikhoan3
     ```

3. **Chọn định dạng xuất:** PDF hoặc PNG

4. **Bấm nút "Thực thi"**

5. **Theo dõi tiến trình trong phần "Trạng thái"**

## Quy trình hoạt động

1. **Automation Browser:**
   - Mở trình duyệt Chrome cho mỗi tài khoản
   - Truy cập https://chungchitaphuan.vn/dang-nhap
   - Điền username và password (123456)
   - Đăng nhập

2. **Điều hướng:**
   - Truy cập trang khóa học
   - Click nút để mở popup

3. **Tải ảnh:**
   - Tìm thẻ img trong popup
   - Tải ảnh về thư mục theo ngày
   - Đặt tên file theo username_timestamp

4. **Ghép ảnh:**
   - Layout 2 cột x 4 hàng
   - Margin 4mm từ các cạnh
   - Khoảng cách 4mm giữa các ảnh
   - Xuất PDF/PNG với độ phân giải 300 DPI

## Lưu ý

- **Cần kết nối Internet** để truy cập website
- **Chrome browser** cần được cài đặt
- **Thời gian chạy** phụ thuộc vào số lượng tài khoản
- **File xuất ra** được lưu trong thư mục `output/`
- **Ảnh tải về** được lưu trong `downloads/YYYY-MM-DD/`

## Xử lý lỗi

- Nếu không đăng nhập được: Kiểm tra tài khoản/mật khẩu
- Nếu không tải được ảnh: Kiểm tra kết nối mạng
- Nếu không ghép được ảnh: Kiểm tra file ảnh trong thư mục downloads

## Công nghệ sử dụng

- **Python 3.8+**
- **PyQt5** - Giao diện desktop
- **Selenium** - Tự động hóa trình duyệt
- **Pillow (PIL)** - Xử lý ảnh
- **ReportLab** - Tạo PDF
- **Requests** - Tải file
- **WebDriver Manager** - Quản lý ChromeDriver
