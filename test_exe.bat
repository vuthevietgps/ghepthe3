@echo off
echo ===============================================
echo         TEST FILE EXE BROWSER AUTOMATION
echo ===============================================
echo.

set "EXE_PATH=dist\BrowserAutomation.exe"

echo 🔍 Kiểm tra file EXE...
if exist "%EXE_PATH%" (
    echo ✅ File EXE tồn tại: %EXE_PATH%
    
    echo.
    echo 📊 Thông tin file:
    dir "%EXE_PATH%" | find ".exe"
    
    echo.
    echo 🚀 Khởi chạy test EXE...
    echo.
    echo ⚠️  LƯU Ý:
    echo    - Ứng dụng sẽ mở trong cửa sổ riêng
    echo    - Có thể mất 5-10 giây để khởi động lần đầu
    echo    - Đảm bảo Chrome đã được cài đặt
    echo.
    
    choice /C YN /M "Bạn có muốn chạy test EXE không? (Y/N)"
    
    if errorlevel 2 (
        echo.
        echo ❌ Hủy test.
        goto :end
    )
    
    echo.
    echo 🎯 Đang khởi chạy EXE...
    start "" "%EXE_PATH%"
    
    echo.
    echo ✅ EXE đã được khởi chạy!
    echo.
    echo 📋 Hướng dẫn test:
    echo    1. Nhập vài tài khoản test (username:password)
    echo    2. Chọn định dạng PDF hoặc PNG
    echo    3. Bấm "Thực thi" để test
    echo    4. Kiểm tra thư mục output/ để xem kết quả
    echo.
    
) else (
    echo ❌ File EXE không tồn tại!
    echo.
    echo 🔧 Vui lòng chạy build_exe.bat trước để tạo file EXE.
    echo.
)

:end
echo.
pause
