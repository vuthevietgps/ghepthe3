# ✅ Đã cập nhật spacing thành 5mm!

## 🎯 Những gì đã thay đổi:

### 📐 Spacing mới (5mm):
- **Margin từ mép trang**: 5mm ở tất cả 4 cạnh (trên, dưới, trái, phải)
- **Khoảng cách giữa các ảnh**: 5mm (theo chiều ngang và dọc)
- **Áp dụng cho**: Cả PDF và PNG

### 🔧 Cập nhật kỹ thuật:

#### File: `src/services/image_merger.py`
1. **calculate_image_size()**: Cập nhật margin và spacing từ 4mm → 5mm
2. **PNG generation**: Tất cả vị trí ảnh sử dụng spacing_px = 5mm
3. **PDF generation**: Tất cả vị trí ảnh sử dụng spacing = 5mm

#### Công thức tính toán:
```python
# Margin và spacing 5mm
margin_px = int(5 * 300 / 25.4)  # 59px at 300 DPI
spacing_px = int(5 * 300 / 25.4)  # 59px

# Kích thước ảnh
img_width = (usable_width - spacing_px) // 2     # 2 cột
img_height = (usable_height - (3 * spacing_px)) // 4  # 4 hàng

# Vị trí ảnh
x = margin_px + col * (img_width + spacing_px)
y = margin_px + row * (img_height + spacing_px)
```

## 📊 Test Results:
✅ **PDF**: 9 ảnh → 2 trang (8+1) - 48,795 bytes  
✅ **PNG**: 9 ảnh → 2 files (8+1) - Layout chính xác  
✅ **Spacing**: 5mm uniform ở tất cả vị trí  

## 🎨 Layout mới:
```
┌─5mm─┬────────────┬─5mm─┬────────────┬─5mm─┐
│     │   Ảnh 1    │     │   Ảnh 2    │     │ 5mm
├─────┼────────────┼─────┼────────────┼─────┤
│     │   Ảnh 3    │     │   Ảnh 4    │     │ 5mm
├─────┼────────────┼─────┼────────────┼─────┤
│     │   Ảnh 5    │     │   Ảnh 6    │     │ 5mm  
├─────┼────────────┼─────┼────────────┼─────┤
│     │   Ảnh 7    │     │   Ảnh 8    │     │ 5mm
└─────┴────────────┴─────┴────────────┴─────┘
```

## 🚀 Ready to use!
Bây giờ ứng dụng sẽ tạo PDF và PNG với spacing 5mm đồng đều ở mọi vị trí. Chạy lại ứng dụng để test với tài khoản thực!
