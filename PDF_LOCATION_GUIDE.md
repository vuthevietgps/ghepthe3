# 📁 VỊ TRÍ FILE PDF KHI CHẠY FILE EXE

## 🎯 TÓM TẮT NHANH:
**File PDF sẽ được tạo trong thư mục `output/` tại cùng vị trí với file `BrowserAutomation.exe`**

## 📋 CHI TIẾT VỊ TRÍ:

### 🔍 Quy tắc tạo thư mục output:
- Khi chạy file EXE, ứng dụng sẽ tự động tạo thư mục `output/` 
- Thư mục này được tạo **tại cùng vị trí với file EXE**
- Không phải tại thư mục development ban đầu

### 📂 Ví dụ cụ thể:

#### Trường hợp 1: EXE ở Desktop
```
C:\Users\PC\Desktop\
├── BrowserAutomation.exe
└── output/                    ← File PDF ở đây
    ├── merged_images_20250901_123456.pdf
    └── merged_images_20250901_123456_page_1.png
```

#### Trường hợp 2: EXE ở Downloads
```
C:\Users\PC\Downloads\
├── BrowserAutomation.exe
└── output/                    ← File PDF ở đây
    ├── merged_images_20250901_123456.pdf
    └── merged_images_20250901_123456_page_1.png
```

#### Trường hợp 3: EXE ở thư mục tùy chỉnh
```
D:\MyApps\BrowserAutomation\
├── BrowserAutomation.exe
└── output/                    ← File PDF ở đây
    ├── merged_images_20250901_123456.pdf
    └── merged_images_20250901_123456_page_1.png
```

## 🚀 CÁCH TÌM FILE PDF:

### Phương pháp 1: Tự động mở thư mục
1. Chạy `BrowserAutomation.exe`
2. Sau khi hoàn thành, ứng dụng hiển thị đường dẫn file
3. Click vào đường dẫn hoặc copy để mở thư mục

### Phương pháp 2: Tìm thủ công
1. Đi đến thư mục chứa `BrowserAutomation.exe`
2. Tìm thư mục `output/` trong cùng thư mục đó
3. File PDF sẽ có tên dạng: `merged_images_YYYYMMDD_HHMMSS.pdf`

### Phương pháp 3: Dùng Windows Search
1. Mở Windows Search (phím Windows + S)
2. Tìm kiếm: `merged_images_*.pdf`
3. Lọc theo ngày tạo gần nhất

## 📁 CẤU TRÚC THỬ MỤC KHI CHẠY:

### Trước khi chạy:
```
📂 [Thư mục chứa EXE]/
└── 📄 BrowserAutomation.exe
```

### Sau khi chạy lần đầu:
```
📂 [Thư mục chứa EXE]/
├── 📄 BrowserAutomation.exe
├── 📁 output/                 ← Tự động tạo
├── 📁 downloads/              ← Tự động tạo
│   └── 📁 2025-09-01/
│       ├── 🖼️ user1@gmail.com_123456.jpg
│       └── 🖼️ user2@gmail.com_123456.jpg
└── 📁 output/
    ├── 📄 merged_images_20250901_123456.pdf
    └── 🖼️ merged_images_20250901_123456_page_1.png
```

## ⚠️ LƯU Ý QUAN TRỌNG:

### 🔐 Quyền ghi file:
- Đảm bảo thư mục chứa EXE có quyền ghi
- Tránh đặt EXE trong `C:\Program Files\` (cần quyền admin)
- Khuyến nghị: Desktop, Downloads, hoặc thư mục người dùng

### 🧹 Quản lý file:
- Thư mục `downloads/` chứa ảnh gốc tải về
- Thư mục `output/` chứa file PDF/PNG đã ghép
- File có timestamp để tránh trùng lặp
- Có thể xóa file cũ để tiết kiệm dung lượng

### 🎯 Troubleshooting:
- **Không tìm thấy file**: Kiểm tra thư mục chứa EXE
- **Lỗi ghi file**: Chạy EXE với quyền admin
- **Thư mục không tạo**: Kiểm tra quyền write trên thư mục

## 📞 HƯỚNG DẪN NHANH:

### ✅ Cách nhanh nhất tìm file:
1. **Right-click** vào file `BrowserAutomation.exe`
2. Chọn **"Open file location"**  
3. Tìm thư mục `output/` trong cùng thư mục đó
4. File PDF sẽ có tên theo format: `merged_images_[DATE]_[TIME].pdf`

---

## 🎉 TÓM LẠI:
**File PDF luôn được tạo trong thư mục `output/` tại cùng vị trí với file `BrowserAutomation.exe` bạn đang chạy!**
