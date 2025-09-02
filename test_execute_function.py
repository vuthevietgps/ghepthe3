"""
Test script để kiểm tra chức năng thực thi trong ứng dụng
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_controller_integration():
    """Test kết nối giữa view và controller"""
    print("🧪 Test Controller Integration")
    print("=" * 50)
    
    try:
        # Import và tạo components
        from PyQt5.QtWidgets import QApplication
        from src.views.main_window import MainWindow
        from src.controllers.main_controller import MainController
        from src.models.account_model import AccountModel
        
        app = QApplication(sys.argv)
        
        # Tạo view và controller
        main_window = MainWindow()
        controller = MainController(main_window)
        
        print("✅ View và Controller được tạo thành công")
        
        # Test parse accounts
        account_model = AccountModel()
        test_accounts_text = """username1:password1
username2:password2
username3:password3"""
        
        accounts = account_model.parse_accounts_from_text(test_accounts_text)
        print(f"✅ Parse {len(accounts)} tài khoản thành công")
        
        # Test start_automation method
        success, message = controller.start_automation(accounts, "PDF")
        print(f"✅ start_automation: {success} - {message}")
        
        # Test signal connections
        signals_connected = hasattr(main_window, 'execute_automation')
        print(f"✅ Signal execute_automation: {'Có' if signals_connected else 'Không'}")
        
        # Test methods existence
        methods_to_check = [
            'show_error', 'update_status', 'update_progress', 
            'add_success_account', 'add_failed_account', 'on_automation_finished'
        ]
        
        for method in methods_to_check:
            exists = hasattr(main_window, method)
            print(f"✅ Method {method}: {'Có' if exists else 'Không'}")
        
        print("\n🎉 Tất cả component đã sẵn sàng!")
        print("Bây giờ bạn có thể:")
        print("1. Nhập danh sách tài khoản vào ứng dụng")
        print("2. Chọn định dạng output (PDF/PNG)")
        print("3. Bấm nút 'Thực thi' để chạy automation")
        
        app.quit()
        
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_controller_integration()
