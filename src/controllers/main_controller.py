"""
Controller chính để điều khiển luồng ứng dụng
"""
import threading
import os
import concurrent.futures
from typing import List, Optional

from PyQt5.QtCore import QObject, QThread, pyqtSignal

from ..models.account_model import Account
from ..services.browser_automation import BrowserAutomation
from ..services.image_merger import ImageMerger

class AutomationWorker(QThread):
    """Worker thread để chạy automation"""
    
    # Signals
    status_updated = pyqtSignal(str)
    progress_updated = pyqtSignal(int)
    account_success = pyqtSignal(str)
    account_failed = pyqtSignal(str, str)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, accounts: List[Account], output_format: str = "PDF"):
        super().__init__()
        self.accounts = accounts
        self.output_format = output_format
        
        # Services
        self.image_merger = ImageMerger()
        
        # Tracking
        self.downloaded_images: List[str] = []
        self.successful_accounts: List[str] = []
        self.failed_accounts: List[tuple] = []
        
        # Parallel processing settings
        self.max_workers = min(5, len(accounts))  # Tối đa 5 browser đồng thời
    
    def process_single_account(self, account: Account) -> tuple:
        """Xử lý 1 tài khoản"""
        browser_automation = None
        try:
            browser_automation = BrowserAutomation()
            
            # Process account
            image_path, error_message = browser_automation.process_account(
                account.username, 
                account.password
            )
            
            return (account.username, image_path or "", error_message)
                
        except Exception as e:
            return (account.username, "", f"Exception: {str(e)}")
        finally:
            # Cleanup được xử lý trong browser_automation.process_account
            pass
    
    def run(self):
        """Chạy quá trình automation với parallel processing"""
        try:
            total_accounts = len(self.accounts)
            self.status_updated.emit(f"🚀 Bắt đầu xử lý {total_accounts} tài khoản đồng thời (tối đa {self.max_workers} browser)...")
            
            # Xử lý parallel với ThreadPoolExecutor
            with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                # Submit tất cả các tasks
                future_to_account = {
                    executor.submit(self.process_single_account, account): account 
                    for account in self.accounts
                }
                
                completed = 0
                
                # Xử lý kết quả khi hoàn thành
                for future in concurrent.futures.as_completed(future_to_account):
                    account = future_to_account[future]
                    
                    try:
                        username, image_path, error_message = future.result()
                        
                        if image_path and not error_message and os.path.exists(image_path):
                            # Thành công
                            self.downloaded_images.append(image_path)
                            self.successful_accounts.append(username)
                            self.account_success.emit(username)
                            self.status_updated.emit(f"✅ Thành công: {username}")
                        else:
                            # Thất bại
                            error_msg = error_message or "Không thể tải ảnh"
                            self.failed_accounts.append((username, error_msg))
                            self.account_failed.emit(username, error_msg)
                            self.status_updated.emit(f"❌ Thất bại: {username} - {error_msg}")
                        
                    except Exception as e:
                        # Lỗi exception
                        error_msg = f"Exception: {str(e)}"
                        self.failed_accounts.append((account.username, error_msg))
                        self.account_failed.emit(account.username, error_msg)
                        self.status_updated.emit(f"💥 Lỗi: {account.username} - {error_msg}")
                    
                    # Cập nhật progress
                    completed += 1
                    progress = int(completed / total_accounts * 80)  # 80% cho download
                    self.progress_updated.emit(progress)
            
            # Tóm tắt kết quả
            success_count = len(self.successful_accounts)
            failed_count = len(self.failed_accounts)
            
            self.status_updated.emit(f"📊 Hoàn thành: {success_count} thành công, {failed_count} thất bại")
            
            # Ghép ảnh nếu có ảnh
            if self.downloaded_images:
                images_count = len(self.downloaded_images)
                pages_needed = (images_count + 7) // 8  # 8 ảnh mỗi trang (2x4)
                
                self.status_updated.emit(f"🖼️ Đang ghép {images_count} ảnh vào {pages_needed} trang...")
                self.progress_updated.emit(85)
                
                output_path = self.image_merger.merge_images(
                    self.downloaded_images, 
                    self.output_format
                )
                
                if output_path and os.path.exists(output_path):
                    self.progress_updated.emit(100)
                    self.status_updated.emit(f"✅ Đã tạo file: {output_path}")
                    
                    summary = f"""Hoàn thành!
📈 Thống kê: {success_count}/{total_accounts} tài khoản thành công
🖼️ Số ảnh ghép: {images_count} ảnh
📄 Số trang: {pages_needed} trang (8 ảnh/trang)
📁 File được lưu tại: {output_path}
💾 Kích thước: {os.path.getsize(output_path):,} bytes

📋 Chi tiết thất bại:"""
                    
                    if self.failed_accounts:
                        summary += "\n"
                        for username, error in self.failed_accounts[:5]:  # Hiển thị tối đa 5 lỗi
                            summary += f"❌ {username}: {error}\n"
                        if len(self.failed_accounts) > 5:
                            summary += f"... và {len(self.failed_accounts) - 5} lỗi khác"
                    
                    self.finished.emit(True, summary)
                else:
                    self.finished.emit(False, "Lỗi: Không thể ghép ảnh!")
            else:
                error_summary = f"Không có ảnh nào được tải về!\n{failed_count}/{total_accounts} tài khoản thất bại.\n\nCác lỗi chính:\n"
                
                # Thống kê lỗi
                error_types = {}
                for username, error in self.failed_accounts:
                    error_type = error.split(':')[0] if ':' in error else error
                    error_types[error_type] = error_types.get(error_type, 0) + 1
                
                for error_type, count in error_types.items():
                    error_summary += f"• {error_type}: {count} lần\n"
                
                self.finished.emit(False, error_summary)
                
        except Exception as e:
            self.status_updated.emit(f"💥 Lỗi nghiêm trọng: {str(e)}")
            self.finished.emit(False, f"Đã xảy ra lỗi nghiêm trọng: {str(e)}")

class MainController(QObject):
    """Controller chính"""
    
    def __init__(self, main_window=None):
        super().__init__()
        self.worker = None
        self.main_window = main_window
        
        # Kết nối signals từ view
        if self.main_window:
            self.main_window.execute_automation.connect(self.on_execute_automation)
    
    def on_execute_automation(self, accounts_text: str, output_format: str):
        """Xử lý khi nhận signal từ view để bắt đầu automation"""
        try:
            # Parse accounts từ text
            from ..models.account_model import AccountModel
            account_model = AccountModel()
            accounts = account_model.parse_accounts_from_text(accounts_text)
            
            if not accounts:
                self.main_window.show_error("Không thể parse tài khoản từ text đã nhập!")
                return
            
            # Bắt đầu automation
            success, message = self.start_automation(accounts, output_format)
            
            if success and self.worker:
                # Kết nối signals của worker với view
                self.worker.status_updated.connect(self.main_window.update_status)
                self.worker.progress_updated.connect(self.main_window.update_progress)
                self.worker.account_success.connect(self.main_window.add_success_account)
                self.worker.account_failed.connect(self.main_window.add_failed_account)
                self.worker.finished.connect(self.main_window.on_automation_finished)
                
                # Disable nút execute và bắt đầu worker
                self.main_window.enable_execute_button(False)
                self.worker.start()
            else:
                self.main_window.show_error(f"Không thể bắt đầu automation: {message}")
                
        except Exception as e:
            self.main_window.show_error(f"Lỗi khi bắt đầu automation: {str(e)}")
        
    def start_automation(self, accounts: List[Account], output_format: str = "PDF"):
        """Bắt đầu quá trình automation"""
        if self.worker and self.worker.isRunning():
            return False, "Đang chạy automation khác!"
        
        if not accounts:
            return False, "Không có tài khoản nào để xử lý!"
        
        self.worker = AutomationWorker(accounts, output_format)
        return True, "Bắt đầu automation thành công!"
    
    def stop_automation(self):
        """Dừng automation"""
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()
            return True
        return False
    
    def get_worker(self) -> Optional[AutomationWorker]:
        """Lấy worker hiện tại"""
        return self.worker