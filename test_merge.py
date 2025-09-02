"""
Script test ghép ảnh với những ảnh đã tải về
"""
import os
import sys
import glob
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.services.image_merger import ImageMerger

def test_merge_downloaded_images():
    """Test ghép ảnh với những ảnh đã tải về"""
    print("=== Test Ghép Ảnh ===")
    
    # Tìm thư mục downloads ngày hôm nay
    today_folder = "downloads/2025-09-01"
    
    if not os.path.exists(today_folder):
        print("❌ Không tìm thấy thư mục downloads ngày hôm nay")
        return
    
    # Lấy danh sách ảnh
    image_paths = glob.glob(os.path.join(today_folder, "*.jpg"))
    image_paths.extend(glob.glob(os.path.join(today_folder, "*.png")))
    
    if not image_paths:
        print("❌ Không tìm thấy ảnh nào trong thư mục")
        return
    
    print(f"✓ Tìm thấy {len(image_paths)} ảnh:")
    for img_path in image_paths:
        print(f"  - {os.path.basename(img_path)}")
    
    # Khởi tạo image merger
    merger = ImageMerger()
    
    # Test ghép ảnh PDF
    print("\n📄 Đang tạo file PDF...")
    pdf_path = merger.merge_images(image_paths, "PDF")
    
    if pdf_path and os.path.exists(pdf_path):
        print(f"✅ Đã tạo file PDF: {pdf_path}")
        print(f"📏 Kích thước file: {os.path.getsize(pdf_path)} bytes")
    else:
        print("❌ Không thể tạo file PDF")
    
    # Test ghép ảnh PNG
    print("\n🖼️ Đang tạo file PNG...")
    png_path = merger.merge_images(image_paths, "PNG")
    
    if png_path and os.path.exists(png_path):
        print(f"✅ Đã tạo file PNG: {png_path}")
        print(f"📏 Kích thước file: {os.path.getsize(png_path)} bytes")
    else:
        print("❌ Không thể tạo file PNG")

if __name__ == "__main__":
    test_merge_downloaded_images()
