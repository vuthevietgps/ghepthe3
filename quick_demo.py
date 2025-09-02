"""
Script demo nhanh để test các tính năng chính của ứng dụng
"""
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.models.account_model import Account, AccountModel
from src.services.image_merger import ImageMerger
from src.services.browser_automation import BrowserAutomation

def test_account_parsing():
    """Test parsing tài khoản"""
    print("🧪 Test Account Parsing")
    print("=" * 40)
    
    test_data = """user1|pass1
user2|pass2
user3|pass3"""
    
    model = AccountModel()
    accounts = model.parse_accounts_text(test_data)
    
    print(f"✅ Parsed {len(accounts)} accounts:")
    for i, acc in enumerate(accounts[:3], 1):
        print(f"  {i}. {acc.username} | {acc.password}")
    print()

def test_image_merger():
    """Test image merger với ảnh giả lập"""
    print("🖼️ Test Image Merger")
    print("=" * 40)
    
    # Tạo ảnh test
    from PIL import Image
    os.makedirs("temp_test", exist_ok=True)
    
    test_images = []
    for i in range(3):
        img = Image.new('RGB', (400, 300), (i*80, 100, 200))
        path = f"temp_test/test_{i+1}.jpg"
        img.save(path)
        test_images.append(path)
        print(f"  📸 Tạo: {path}")
    
    # Test merger
    merger = ImageMerger()
    
    # Test PDF
    pdf_path = merger.merge_images(test_images, "PDF")
    if pdf_path and os.path.exists(pdf_path):
        print(f"  ✅ PDF: {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")
    else:
        print("  ❌ PDF failed")
    
    # Test PNG
    png_path = merger.merge_images(test_images, "PNG")
    if png_path and os.path.exists(png_path):
        print(f"  ✅ PNG: {png_path} ({os.path.getsize(png_path):,} bytes)")
    else:
        print("  ❌ PNG failed")
    
    # Cleanup
    for img in test_images:
        try:
            os.remove(img)
        except:
            pass
    try:
        os.rmdir("temp_test")
    except:
        pass
    print()

def test_browser_automation():
    """Test browser automation (chỉ khởi tạo)"""
    print("🌐 Test Browser Automation")
    print("=" * 40)
    
    try:
        automation = BrowserAutomation()
        print("  ✅ BrowserAutomation khởi tạo thành công")
        print(f"  📱 Headless: {automation.headless}")
        print(f"  ⏱️ Timeout: {automation.timeout}s")
        print(f"  🔍 Target URL: {automation.target_url}")
    except Exception as e:
        print(f"  ❌ Lỗi: {e}")
    print()

def test_multipage_calculation():
    """Test tính toán multi-page"""
    print("📄 Test Multi-page Calculation") 
    print("=" * 40)
    
    test_cases = [1, 5, 8, 9, 12, 16, 20]
    
    for images_count in test_cases:
        pages_needed = (images_count + 7) // 8
        print(f"  📊 {images_count:2d} ảnh → {pages_needed} trang")
    print()

def main():
    """Chạy tất cả tests"""
    print("🚀 Demo Features Test")
    print("=" * 50)
    print()
    
    test_account_parsing()
    test_image_merger()
    test_browser_automation()
    test_multipage_calculation()
    
    print("🎉 Demo hoàn thành!")
    print("💡 Để test đầy đủ, hãy chạy ứng dụng GUI: python main.py")

if __name__ == "__main__":
    main()
