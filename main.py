"""
File chính để chạy ứng dụng
"""
import sys
import os

# Thêm thư mục gốc vào Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PyQt5.QtWidgets import QApplication
from src.views.main_window import MainWindow
from src.controllers.main_controller import MainController

def main():
    """Hàm main để khởi chạy ứng dụng"""
    # Tạo ứng dụng PyQt5
    app = QApplication(sys.argv)
    
    # Tạo view
    main_window = MainWindow()
    
    # Tạo controller
    controller = MainController(main_window)
    
    # Hiển thị cửa sổ
    main_window.show()
    
    # Chạy ứng dụng
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
