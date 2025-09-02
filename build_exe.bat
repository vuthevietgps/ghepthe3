@echo off
echo ===============================================
echo      ĐÓNG GÓI ỨNG DỤNG BROWSER AUTOMATION
echo ===============================================
echo.

echo 🔧 Bắt đầu đóng gói với PyInstaller...
echo.

REM Xóa thư mục build và dist cũ nếu có
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"

REM Chạy PyInstaller
python -m PyInstaller browser_automation.spec

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ ĐÓNG GÓI THÀNH CÔNG!
    echo.
    echo 📁 File EXE được tạo tại: dist\BrowserAutomation.exe
    echo 💾 Kích thước: 
    dir "dist\BrowserAutomation.exe" | find ".exe"
    echo.
    echo 🚀 Hướng dẫn sử dụng:
    echo    1. Copy file BrowserAutomation.exe sang máy khác
    echo    2. Đảm bảo Chrome đã được cài đặt
    echo    3. Chạy file exe để sử dụng
    echo.
    echo 📋 Lưu ý:
    echo    - File exe độc lập, không cần cài Python
    echo    - Cần có kết nối internet để truy cập website
    echo    - Hỗ trợ Windows 10/11
    echo.
) else (
    echo.
    echo ❌ ĐÓNG GÓI THẤT BẠI!
    echo Vui lòng kiểm tra lỗi ở trên và thử lại.
    echo.
)

pause
