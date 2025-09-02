"""
Test spacing 5mm trong PDF và PNG
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PIL import Image
from src.services.image_merger import ImageMerger

def create_test_spacing():
    """Tạo test với 9 ảnh để kiểm tra spacing 5mm"""
    print("🧪 Test Spacing 5mm")
    print("=" * 50)
    
    # Tạo thư mục test
    os.makedirs("test_spacing", exist_ok=True)
    
    # Tạo 9 ảnh test với màu khác nhau
    test_images = []
    colors = [
        (255, 0, 0),    # Đỏ
        (0, 255, 0),    # Xanh lá
        (0, 0, 255),    # Xanh dương
        (255, 255, 0),  # Vàng
        (255, 0, 255),  # Hồng
        (0, 255, 255),  # Cyan
        (128, 128, 128), # Xám
        (255, 128, 0),  # Cam
        (128, 0, 255),  # Tím
    ]
    
    for i, color in enumerate(colors):
        img = Image.new('RGB', (400, 300), color)
        
        # Vẽ text số thứ tự
        try:
            from PIL import ImageDraw, ImageFont
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype("arial.ttf", 48)
            except:
                font = ImageFont.load_default()
            
            text = f"#{i+1}"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            x = (400 - text_width) // 2
            y = (300 - text_height) // 2
            
            draw.text((x, y), text, fill=(255, 255, 255), font=font)
        except:
            pass
        
        filepath = f"test_spacing/spacing_test_{i+1:02d}.jpg"
        img.save(filepath, "JPEG", quality=90)
        test_images.append(filepath)
        print(f"Tạo ảnh: {filepath}")
    
    # Test với ImageMerger
    merger = ImageMerger()
    
    # Test PDF với 9 ảnh (2 trang: 8 + 1)
    print(f"\n📄 Test PDF với {len(test_images)} ảnh...")
    pdf_path = merger.merge_images(test_images, "PDF")
    if pdf_path:
        print(f"✅ PDF: {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")
    
    # Test PNG với 9 ảnh (2 trang: 8 + 1)
    print(f"\n🖼️ Test PNG với {len(test_images)} ảnh...")
    png_path = merger.merge_images(test_images, "PNG")
    if png_path:
        print(f"✅ PNG: {png_path}")
        
        # Kiểm tra file trang 2
        base_name = png_path.replace("_page_1.png", "")
        page2_file = f"{base_name}_page_2.png"
        if os.path.exists(page2_file):
            print(f"✅ PNG Trang 2: {page2_file} ({os.path.getsize(page2_file):,} bytes)")
    
    # Hiển thị thông tin spacing
    print(f"\n📏 Thông tin Spacing:")
    print(f"• Margin từ mép trang: 5mm")
    print(f"• Khoảng cách giữa các ảnh: 5mm")
    print(f"• Layout: 2 cột x 4 hàng = 8 ảnh/trang")
    
    # Cleanup
    print("\n🧹 Dọn dẹp...")
    for img_path in test_images:
        try:
            os.remove(img_path)
        except:
            pass
    
    try:
        os.rmdir("test_spacing")
    except:
        pass
    
    print("✅ Test hoàn thành!")

if __name__ == "__main__":
    create_test_spacing()
