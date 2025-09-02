# Hướng dẫn Cài đặt và Chạy Ứng dụng

## Bước 1: Cài đặt Python

1. **Tải Python 3.8 hoặc mới hơn:**
   - Truy cập: https://www.python.org/downloads/
   - Tải phiên bản Python 3.8+ cho Windows
   - **Quan trọng:** Tick vào "Add Python to PATH" khi cài đặt

2. **Kiểm tra cài đặt:**
   ```cmd
   python --version
   pip --version
   ```

## Bước 2: Cài đặt Dependencies

Mở Command Prompt hoặc PowerShell trong thư mục dự án và chạy:

```cmd
pip install -r requirements.txt
```

Hoặc cài đặt từng thư viện:
```cmd
pip install PyQt5==5.15.10
pip install selenium==4.15.2
pip install Pillow==10.0.1
pip install reportlab==4.0.4
pip install requests==2.31.0
pip install webdriver-manager==4.0.1
```

## Bước 3: Cài đặt Chrome Browser

- Tải và cài đặt Google Chrome từ: https://www.google.com/chrome/
- ChromeDriver sẽ được tự động tải khi chạy ứng dụng

## Bước 4: Chạy Ứng dụng

```cmd
python main.py
```

Hoặc double-click vào file `run.bat`

## Xử lý lỗi thường gặp

### Lỗi "pip không được nhận dạng"
- Python chưa được thêm vào PATH
- Cài đặt lại Python và tick "Add Python to PATH"

### Lỗi "No module named ..."
- Chạy lại: `pip install -r requirements.txt`

### Lỗi ChromeDriver
- Đảm bảo Chrome đã được cài đặt
- Kiểm tra kết nối internet (để tải ChromeDriver)

## Cách sử dụng

1. **Mở ứng dụng:** Chạy `python main.py`

2. **Nhập tài khoản:** 
   - Mỗi dòng một tài khoản trong text area
   - Ví dụ:
     ```
     user1
     user2
     user3
     ```

3. **Chọn format:** PDF hoặc PNG

4. **Bấm "Thực thi":** Theo dõi tiến trình trong phần trạng thái

5. **Kết quả:** 
   - Ảnh tải về: `downloads/YYYY-MM-DD/`
   - File ghép: `output/merged_images_YYYYMMDD_HHMMSS.pdf/png`
