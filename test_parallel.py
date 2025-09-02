"""
Script test parallel processing
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PyQt5.QtWidgets import QApplication
from src.views.main_window import MainWindow
from src.controllers.main_controller import MainController

def test_parallel_ui():
    """Test giao diện mới với parallel processing"""
    print("🧪 Testing Enhanced UI with Parallel Processing...")
    
    # Tạo ứng dụng PyQt5
    app = QApplication(sys.argv)
    
    # Tạo view
    main_window = MainWindow()
    
    # Tạo controller
    controller = MainController(main_window)
    
    # Điền sẵn dữ liệu test
    test_accounts = """testuser1
testuser2
testuser3
testuser4
testuser5"""
    
    main_window.accounts_text.setPlainText(test_accounts)
    
    print("✅ UI initialized with enhanced features:")
    print("  - Parallel browser processing")
    print("  - Success/Failed accounts display")
    print("  - Reset button")
    print("  - Better status tracking")
    
    # Hiển thị cửa sổ
    main_window.show()
    
    print("\n🚀 Application started! You can now:")
    print("  1. See the enhanced UI with success/failed sections")
    print("  2. Test parallel processing with multiple accounts")
    print("  3. Use the Reset button to clear and restart")
    print("  4. Monitor real-time status of each account")
    
    # Chạy ứng dụng
    sys.exit(app.exec_())

if __name__ == "__main__":
    test_parallel_ui()
