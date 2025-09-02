# PowerShell script to check and setup the application
Write-Host "=== Kiểm tra môi trường ===" -ForegroundColor Green

# Check Python
Write-Host "Checking Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
        
        # Check pip
        Write-Host "Checking pip..." -ForegroundColor Yellow
        $pipVersion = pip --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ pip found: $pipVersion" -ForegroundColor Green
            
            # Install dependencies
            Write-Host "Installing dependencies..." -ForegroundColor Yellow
            pip install -r requirements.txt
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host "✓ Dependencies installed successfully!" -ForegroundColor Green
                
                # Run application
                Write-Host "Starting application..." -ForegroundColor Green
                python main.py
            } else {
                Write-Host "✗ Failed to install dependencies" -ForegroundColor Red
            }
        } else {
            Write-Host "✗ pip not found" -ForegroundColor Red
        }
    } else {
        Write-Host "✗ Python not found" -ForegroundColor Red
    }
} catch {
    Write-Host "✗ Python not found or not in PATH" -ForegroundColor Red
}

Write-Host "`n=== Hướng dẫn ===" -ForegroundColor Green
Write-Host "Nếu Python chưa được cài đặt:" -ForegroundColor Yellow
Write-Host "1. Tải Python từ: https://www.python.org/downloads/" -ForegroundColor White
Write-Host "2. Cài đặt và tick 'Add Python to PATH'" -ForegroundColor White
Write-Host "3. Khởi động lại PowerShell và chạy lại script này" -ForegroundColor White

Write-Host "`nPress any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
