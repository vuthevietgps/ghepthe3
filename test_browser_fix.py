"""
Test script để kiểm tra browser automation sau khi sửa lỗi
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.services.browser_automation import BrowserAutomation

def test_single_account():
    """Test một tài khoản đơn lẻ"""
    print("🧪 Test Browser Automation với 1 tài khoản...")
    
    automation = BrowserAutomation()
    
    # Test với tài khoản
    test_username = "testuser123"
    test_password = "123456"
    
    print(f"🔄 Đang test tài khoản: {test_username}")
    
    try:
        result = automation.process_account(test_username, test_password)
        
        if len(result) == 2:  # tuple (image_path, error_message)
            image_path, error_message = result
            
            if image_path:
                print(f"✅ Thành công: {image_path}")
            else:
                print(f"❌ Thất bại: {error_message}")
        else:
            print(f"⚠️ Unexpected result format: {result}")
            
    except Exception as e:
        print(f"💥 Exception: {e}")
    finally:
        automation.close_all_drivers()
    
    print("✓ Test hoàn thành")

def verify_browser_automation():
    """Verify browser automation functions"""
    print("🔍 Verify Browser Automation Functions...")
    
    automation = BrowserAutomation()
    
    # Check methods exist
    methods = ['create_driver', 'login_account', 'navigate_to_course', 
               'click_course_button', 'download_image_from_popup', 'process_account']
    
    for method in methods:
        if hasattr(automation, method):
            print(f"✅ {method}: OK")
        else:
            print(f"❌ {method}: Missing")
    
    # Check download folder
    if hasattr(automation, 'download_folder'):
        print(f"✅ download_folder: {automation.download_folder}")
    else:
        print(f"❌ download_folder: Missing")

if __name__ == "__main__":
    print("🔧 Test Browser Automation After Bug Fix")
    print("="*50)
    
    verify_browser_automation()
    print()
    
    # Uncomment để test thực tế (sẽ mở browser)
    # test_single_account()
    
    print("\n💡 Để test thực tế, uncomment test_single_account() và chạy lại")
    print("🚀 Hoặc chạy ứng dụng chính: python main.py")
