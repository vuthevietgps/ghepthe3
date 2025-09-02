# 🔧 Hướng Dẫn Sử Dụng Ứng Dụng

## 🚀 Bước 1: Khởi chạy ứng dụng
```bash
cd "c:\Users\PC\Documents\code\ghepthe3"
python main.py
```

## 📝 Bước 2: Nhập danh sách tài khoản
Trong ô "Danh sách tài khoản", nhập theo format:
```
username1:password1
username2:password2
username3:password3
...
```

**Ví dụ:**
```
testuser1:testpass1
testuser2:testpass2
testuser3:testpass3
```

## ⚙️ Bước 3: Chọn định dạng output
- **PDF**: Tạo file PDF multi-page (8 ảnh/trang)
- **PNG**: Tạo nhiều file PNG (8 ảnh/file)

## ▶️ Bước 4: Thực thi
1. Bấm nút **"Thực thi"**
2. Ứng dụng sẽ:
   - Hiển thị progress bar
   - Cập nhật trạng thái real-time
   - Hiển thị danh sách thành công/thất bại
   - Tạo file output trong thư mục `output/`

## 📊 Theo dõi tiến trình
- **Progress bar**: Hiển thị % hoàn thành
- **Status**: Cập nhật trạng thái hiện tại
- **Success list**: Danh sách tài khoản thành công
- **Failed list**: Danh sách tài khoản thất bại + lý do

## 🔄 Reset
Bấm nút **"Reset"** để:
- Xóa tất cả dữ liệu
- Reset về trạng thái ban đầu
- Cho phép chạy automation mới

## 📁 Kết quả
Files được lưu trong thư mục `output/`:
- **PDF**: `merged_images_YYYYMMDD_HHMMSS.pdf`
- **PNG**: `merged_images_YYYYMMDD_HHMMSS_page_X.png`

## ⚠️ Lưu ý
- Ứng dụng hỗ trợ tối đa 5 browser đồng thời
- Mỗi trang A4 chứa tối đa 8 ảnh (2x4 layout)
- Tự động tạo nhiều trang khi >8 ảnh
- Cần có kết nối internet để truy cập website

## 🐛 Troubleshooting
- **Nút Thực thi không hoạt động**: Kiểm tra đã nhập tài khoản chưa
- **Browser không mở**: Kiểm tra Chrome đã cài đặt chưa
- **Không có ảnh**: Kiểm tra website có hoạt động không
- **File không tạo được**: Kiểm tra quyền ghi vào thư mục output
