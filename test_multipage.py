"""
Test script để tạo PDF với nhiều trang từ 12 ảnh giả lập
"""
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PIL import Image
from src.services.image_merger import ImageMerger

def create_test_images():
    """Tạo 12 ảnh test"""
    os.makedirs("test_images", exist_ok=True)
    
    images = []
    for i in range(12):
        # Tạo ảnh màu khác nhau
        color = (255 - i*20, i*20, 128)
        img = Image.new('RGB', (400, 300), color)
        
        # Vẽ text số thứ tự
        try:
            from PIL import ImageDraw, ImageFont
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype("arial.ttf", 48)
            except:
                font = ImageFont.load_default()
            
            text = f"Image {i+1}"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            x = (400 - text_width) // 2
            y = (300 - text_height) // 2
            
            draw.text((x, y), text, fill=(255, 255, 255), font=font)
        except:
            pass
        
        filepath = f"test_images/test_image_{i+1:02d}.jpg"
        img.save(filepath, "JPEG", quality=90)
        images.append(filepath)
        print(f"Tạo ảnh: {filepath}")
    
    return images

def test_multipage_pdf():
    """Test tính năng multi-page PDF"""
    print("🧪 Test tính năng Multi-page PDF")
    print("=" * 50)
    
    # Tạo ảnh test
    print("📸 Tạo 12 ảnh test...")
    test_images = create_test_images()
    
    # Tạo merger
    merger = ImageMerger()
    
    # Test PDF với 12 ảnh (sẽ tạo 2 trang: 8 ảnh + 4 ảnh)
    print("\n📄 Tạo PDF với 12 ảnh (2 trang)...")
    pdf_path = merger.merge_images(test_images, "PDF")
    
    if pdf_path and os.path.exists(pdf_path):
        pages_expected = (len(test_images) + 7) // 8
        print(f"✅ PDF đã tạo: {pdf_path}")
        print(f"📊 Số ảnh: {len(test_images)}")
        print(f"📄 Số trang dự kiến: {pages_expected}")
        print(f"💾 Kích thước: {os.path.getsize(pdf_path):,} bytes")
    else:
        print("❌ Không thể tạo PDF!")
    
    # Test PNG với 12 ảnh (sẽ tạo 2 file: 8 ảnh + 4 ảnh)
    print("\n🖼️ Tạo PNG với 12 ảnh (2 files)...")
    png_path = merger.merge_images(test_images, "PNG")
    
    if png_path:
        print(f"✅ PNG đã tạo: {png_path}")
        
        # Kiểm tra xem có file nào khác được tạo không
        base_name = png_path.replace("_page_1.png", "")
        page_files = []
        page_num = 1
        while True:
            page_file = f"{base_name}_page_{page_num}.png"
            if os.path.exists(page_file):
                page_files.append(page_file)
                print(f"📄 Trang {page_num}: {page_file} ({os.path.getsize(page_file):,} bytes)")
                page_num += 1
            else:
                break
        
        print(f"📊 Tổng số file PNG: {len(page_files)}")
    else:
        print("❌ Không thể tạo PNG!")
    
    # Cleanup
    print("\n🧹 Dọn dẹp files test...")
    for img_path in test_images:
        try:
            os.remove(img_path)
        except:
            pass
    
    try:
        os.rmdir("test_images")
    except:
        pass

if __name__ == "__main__":
    test_multipage_pdf()
