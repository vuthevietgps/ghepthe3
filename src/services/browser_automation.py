"""
Service để tự động hóa trình duyệt
"""
import time
import os
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from datetime import datetime
from typing import List, Tuple

class BrowserAutomation:
    def __init__(self):
        self.drivers = []
        self.download_folder = self._create_download_folder()
    
    def _create_download_folder(self) -> str:
        """Tạo thư mục download theo ngày tháng năm"""
        today = datetime.now().strftime("%Y-%m-%d")
        folder_path = os.path.join("downloads", today)
        os.makedirs(folder_path, exist_ok=True)
        return folder_path
    
    def create_driver(self) -> webdriver.Chrome:
        """Tạo driver Chrome mới"""
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        # Thiết lập thư mục download
        prefs = {
            "download.default_directory": os.path.abspath(self.download_folder),
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        self.drivers.append(driver)
        return driver
    
    def login_account(self, driver: webdriver.Chrome, username: str, password: str) -> bool:
        """Đăng nhập tài khoản"""
        try:
            print(f"🔐 Đăng nhập tài khoản: {username}")
            
            # Truy cập trang đăng nhập
            driver.get("https://chungchitaphuan.vn/dang-nhap")
            
            # Chờ trang load
            wait = WebDriverWait(driver, 10)
            
            # Điền username
            username_field = wait.until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="app"]/div[1]/div/div[2]/div/form/div[3]/div/div/span/input'))
            )
            username_field.clear()
            username_field.send_keys(username)
            
            # Điền password
            password_field = wait.until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="app"]/div[1]/div/div[2]/div/form/div[5]/div/div/span/span/input'))
            )
            password_field.clear()
            password_field.send_keys(password)
            
            # Click nút đăng nhập
            login_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div[1]/div/div[2]/div/form/div[7]/button'))
            )
            login_button.click()
            
            # Chờ một chút để đăng nhập thành công
            time.sleep(3)
            
            print(f"✓ Đăng nhập thành công: {username}")
            return True
            
        except (TimeoutException, NoSuchElementException) as e:
            print(f"✗ Lỗi đăng nhập tài khoản {username}: {e}")
            return False
    
    def navigate_to_course(self, driver: webdriver.Chrome) -> bool:
        """Điều hướng đến trang khóa học"""
        try:
            print("🎓 Điều hướng đến trang khóa học...")
            driver.get("https://chungchitaphuan.vn/khoa-hoc/39/khoa-hoc-cap-chung-chi-lai-xe-kinh-doanh-van-tai")
            time.sleep(2)
            print("✓ Đã truy cập trang khóa học")
            return True
        except Exception as e:
            print(f"✗ Lỗi điều hướng đến trang khóa học: {e}")
            return False
    
    def click_course_button(self, driver: webdriver.Chrome) -> bool:
        """Click vào nút trong khóa học để mở popup"""
        try:
            print("🖱️ Click nút mở popup...")
            wait = WebDriverWait(driver, 10)
            course_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="block-course-info"]/div[1]/div/button'))
            )
            course_button.click()
            time.sleep(2)
            print("✓ Đã click nút mở popup")
            return True
        except (TimeoutException, NoSuchElementException) as e:
            print(f"✗ Lỗi click nút khóa học: {e}")
            return False
    
    def download_image_from_popup(self, driver: webdriver.Chrome, username: str) -> tuple:
        """Tải ảnh từ popup
        Returns: (image_path, error_message)
        """
        try:
            wait = WebDriverWait(driver, 15)  # Tăng timeout
            
            # Chờ popup xuất hiện
            print(f"⏳ Chờ popup cho {username}...")
            time.sleep(3)
            
            # Tìm thẻ img trong popup với nhiều selector khác nhau
            img_selectors = [
                'img[data-v-216ee583]',
                'img[src*="uploads/users"]',
                'img[src*="chungchitaphuan.vn"]',
                '.popup img',
                '.modal img',
                'div[role="dialog"] img'
            ]
            
            img_element = None
            img_src = None
            
            for selector in img_selectors:
                try:
                    img_element = wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    img_src = img_element.get_attribute('src')
                    if img_src and 'uploads/users' in img_src:
                        print(f"✓ Tìm thấy ảnh cho {username}: {img_src}")
                        break
                except:
                    continue
            
            if not img_src or 'uploads/users' not in img_src:
                return None, "Không tìm thấy ảnh trong popup"
            
            # Tải ảnh
            response = requests.get(img_src, timeout=30)
            if response.status_code == 200:
                # Tạo tên file từ username và timestamp
                timestamp = datetime.now().strftime("%H%M%S")
                filename = f"{username}_{timestamp}.jpg"
                filepath = os.path.join(self.download_folder, filename)
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                # Kiểm tra file đã tải thành công
                if os.path.exists(filepath) and os.path.getsize(filepath) > 1024:  # >1KB
                    print(f"✓ Đã tải ảnh: {filepath}")
                    return filepath, ""
                else:
                    return None, "File ảnh không hợp lệ"
            else:
                return None, f"Lỗi tải ảnh: HTTP {response.status_code}"
            
        except TimeoutException:
            return None, "Timeout chờ popup"
        except requests.RequestException as e:
            return None, f"Lỗi mạng: {str(e)}"
        except Exception as e:
            return None, f"Lỗi không xác định: {str(e)}"
    
    def process_account(self, username: str, password: str) -> tuple:
        """Xử lý một tài khoản: đăng nhập, điều hướng và tải ảnh
        Returns: (image_path, error_message)
        """
        driver = self.create_driver()
        
        try:
            # Đăng nhập
            if not self.login_account(driver, username, password):
                return None, "Đăng nhập thất bại"
            
            # Điều hướng đến trang khóa học
            if not self.navigate_to_course(driver):
                return None, "Không thể truy cập trang khóa học"
            
            # Click nút để mở popup
            if not self.click_course_button(driver):
                return None, "Không thể mở popup"
            
            # Tải ảnh từ popup
            image_path, error_msg = self.download_image_from_popup(driver, username)
            
            if image_path:
                return image_path, ""
            else:
                return None, error_msg or "Không thể tải ảnh"
            
        except Exception as e:
            return None, f"Lỗi xử lý: {str(e)}"
        finally:
            # Đóng driver cho account này
            try:
                driver.quit()
            except:
                pass
    
    def close_all_drivers(self):
        """Đóng tất cả driver"""
        for driver in self.drivers:
            try:
                driver.quit()
            except:
                pass
        self.drivers.clear()
