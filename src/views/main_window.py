"""
View chính của ứng dụng
"""
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                            QWidget, QTextEdit, QPushButton, QLabel, QProgressBar,
                            QComboBox, QMessageBox, QGroupBox, QGridLayout,
                            QScrollArea, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

class MainWindow(QMainWindow):
    # Signals
    execute_automation = pyqtSignal(str, str)  # accounts_text, output_format
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """Khởi tạo giao diện người dùng"""
        self.setWindowTitle("Ứng dụng Tự động Thao tác Trình duyệt")
        self.setGeometry(100, 100, 800, 700)
        
        # Widget chính
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout chính
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title_label = QLabel("Ứng dụng Tự động Thao tác Trình duyệt")
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        main_layout.addWidget(title_label)
        
        # Group box cho input
        input_group = QGroupBox("Cấu hình")
        input_layout = QVBoxLayout(input_group)
        
        # Label hướng dẫn
        instruction_label = QLabel("Nhập danh sách tài khoản (mỗi dòng một tài khoản):")
        input_layout.addWidget(instruction_label)
        
        # Text area cho danh sách tài khoản
        self.accounts_text = QTextEdit()
        self.accounts_text.setPlaceholderText("Ví dụ:\ntaikhoan1\ntaikhoan2\ntaikhoan3")
        self.accounts_text.setMaximumHeight(200)
        input_layout.addWidget(self.accounts_text)
        
        # Format output
        format_layout = QHBoxLayout()
        format_label = QLabel("Định dạng xuất:")
        format_layout.addWidget(format_label)
        
        self.format_combo = QComboBox()
        self.format_combo.addItems(["PDF", "PNG"])
        self.format_combo.setCurrentText("PDF")
        format_layout.addWidget(self.format_combo)
        format_layout.addStretch()
        
        input_layout.addLayout(format_layout)
        main_layout.addWidget(input_group)
        
        # Group box cho controls
        control_group = QGroupBox("Điều khiển")
        control_layout = QVBoxLayout(control_group)
        
        # Nút thực thi
        buttons_layout = QHBoxLayout()
        
        self.execute_button = QPushButton("Thực thi")
        self.execute_button.setMinimumHeight(50)
        execute_font = QFont()
        execute_font.setPointSize(12)
        execute_font.setBold(True)
        self.execute_button.setFont(execute_font)
        self.execute_button.clicked.connect(self.on_execute_clicked)
        buttons_layout.addWidget(self.execute_button)
        
        # Nút reset
        self.reset_button = QPushButton("Reset")
        self.reset_button.setMinimumHeight(50)
        reset_font = QFont()
        reset_font.setPointSize(12)
        self.reset_button.setFont(reset_font)
        self.reset_button.clicked.connect(self.on_reset_clicked)
        self.reset_button.setStyleSheet("""
            QPushButton {
                background-color: #ff9500;
                border: none;
                color: white;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e6860a;
            }
            QPushButton:pressed {
                background-color: #cc7700;
            }
        """)
        buttons_layout.addWidget(self.reset_button)
        
        control_layout.addLayout(buttons_layout)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        control_layout.addWidget(self.progress_bar)
        
        main_layout.addWidget(control_group)
        
        # Group box cho results
        results_group = QGroupBox("Kết quả")
        results_layout = QGridLayout(results_group)
        
        # Successful accounts
        success_label = QLabel("Tài khoản thành công:")
        results_layout.addWidget(success_label, 0, 0)
        
        self.success_text = QTextEdit()
        self.success_text.setMaximumHeight(100)
        self.success_text.setReadOnly(True)
        self.success_text.setStyleSheet("QTextEdit { background-color: #e8f5e8; }")
        results_layout.addWidget(self.success_text, 1, 0)
        
        # Failed accounts
        failed_label = QLabel("Tài khoản thất bại:")
        results_layout.addWidget(failed_label, 0, 1)
        
        self.failed_text = QTextEdit()
        self.failed_text.setMaximumHeight(100)
        self.failed_text.setReadOnly(True)
        self.failed_text.setStyleSheet("QTextEdit { background-color: #ffe8e8; }")
        results_layout.addWidget(self.failed_text, 1, 1)
        
        main_layout.addWidget(results_group)
        
        # Group box cho status
        status_group = QGroupBox("Trạng thái")
        status_layout = QVBoxLayout(status_group)
        
        # Scroll area cho log
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setMaximumHeight(150)
        
        self.status_label = QLabel("Sẵn sàng...")
        self.status_label.setWordWrap(True)
        self.status_label.setAlignment(Qt.AlignTop)
        self.status_label.setStyleSheet("QLabel { background-color: #f0f0f0; padding: 10px; }")
        
        scroll_area.setWidget(self.status_label)
        status_layout.addWidget(scroll_area)
        
        main_layout.addWidget(status_group)
        
        # Thêm stretch để đẩy các thành phần lên trên
        main_layout.addStretch()
        
        # Style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin: 5px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                border: none;
                color: white;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
            QTextEdit {
                border: 1px solid #ddd;
                border-radius: 3px;
                padding: 5px;
            }
            QComboBox {
                border: 1px solid #ddd;
                border-radius: 3px;
                padding: 5px;
                background-color: white;
            }
        """)
    
    def on_execute_clicked(self):
        """Xử lý khi nhấn nút thực thi"""
        accounts_text = self.accounts_text.toPlainText().strip()
        
        if not accounts_text:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập danh sách tài khoản!")
            return
        
        output_format = self.format_combo.currentText()
        
        # Emit signal để controller xử lý
        self.execute_automation.emit(accounts_text, output_format)
    
    def on_reset_clicked(self):
        """Xử lý khi nhấn nút reset"""
        reply = QMessageBox.question(self, "Xác nhận", 
                                   "Bạn có chắc chắn muốn reset không?\nViệc này sẽ xóa tất cả kết quả hiện tại.",
                                   QMessageBox.Yes | QMessageBox.No,
                                   QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.clear_all_data()
            self.enable_execute_button(True)
    
    def clear_all_data(self):
        """Xóa tất cả dữ liệu"""
        self.accounts_text.clear()
        self.success_text.clear()
        self.failed_text.clear()
        self.clear_status()
        self.hide_progress()
    
    def add_successful_account(self, username: str):
        """Thêm tài khoản thành công"""
        current_text = self.success_text.toPlainText()
        if current_text:
            new_text = current_text + "\n" + username
        else:
            new_text = username
        self.success_text.setPlainText(new_text)
        QApplication.processEvents()
    
    def add_failed_account(self, username: str, reason: str = ""):
        """Thêm tài khoản thất bại"""
        current_text = self.failed_text.toPlainText()
        display_text = f"{username}" + (f" ({reason})" if reason else "")
        if current_text:
            new_text = current_text + "\n" + display_text
        else:
            new_text = display_text
        self.failed_text.setPlainText(new_text)
        QApplication.processEvents()
    
    def set_status(self, message: str):
        """Cập nhật trạng thái"""
        current_text = self.status_label.text()
        if current_text == "Sẵn sàng...":
            new_text = message
        else:
            new_text = current_text + "\n" + message
        
        self.status_label.setText(new_text)
        
        # Auto scroll to bottom
        QApplication.processEvents()
    
    def set_progress(self, value: int):
        """Cập nhật progress bar"""
        self.progress_bar.setValue(value)
        if value > 0:
            self.progress_bar.setVisible(True)
        QApplication.processEvents()
    
    def set_progress_range(self, minimum: int, maximum: int):
        """Thiết lập phạm vi progress bar"""
        self.progress_bar.setRange(minimum, maximum)
        self.progress_bar.setVisible(True)
        QApplication.processEvents()
    
    def enable_execute_button(self, enabled: bool):
        """Kích hoạt/vô hiệu hóa nút thực thi"""
        self.execute_button.setEnabled(enabled)
        QApplication.processEvents()
    
    def show_completion_message(self, success: bool, message: str):
        """Hiển thị thông báo hoàn thành"""
        if success:
            QMessageBox.information(self, "Thành công", message)
        else:
            QMessageBox.critical(self, "Lỗi", message)
    
    def clear_status(self):
        """Xóa trạng thái"""
        self.status_label.setText("Sẵn sàng...")
    
    def hide_progress(self):
        """Ẩn progress bar"""
        self.progress_bar.setVisible(False)
    
    def show_error(self, message: str):
        """Hiển thị thông báo lỗi"""
        QMessageBox.critical(self, "Lỗi", message)
    
    def update_status(self, status: str):
        """Cập nhật trạng thái"""
        self.status_label.setText(status)
        QApplication.processEvents()
    
    def update_progress(self, value: int):
        """Cập nhật progress bar"""
        self.progress_bar.setValue(value)
        QApplication.processEvents()
    
    def add_success_account(self, username: str):
        """Thêm tài khoản thành công (alias cho add_successful_account)"""
        self.add_successful_account(username)
    
    def on_automation_finished(self, success: bool, message: str):
        """Xử lý khi automation hoàn thành"""
        self.enable_execute_button(True)
        self.hide_progress()
        self.show_completion_message(success, message)
