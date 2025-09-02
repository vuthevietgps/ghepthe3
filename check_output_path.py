"""
Script để kiểm tra đường dẫn output khi chạy từ EXE
"""
import os
import sys

def check_output_paths():
    """Kiểm tra các đường dẫn output có thể"""
    print("🔍 KIỂM TRA ĐƯỜNG DẪN OUTPUT")
    print("=" * 50)
    
    # Current working directory
    cwd = os.getcwd()
    print(f"📁 Current working directory: {cwd}")
    
    # Script directory (nơi chứa file python này)
    if hasattr(sys, '_MEIPASS'):
        # Chạy từ PyInstaller EXE
        script_dir = sys._MEIPASS
        exe_dir = os.path.dirname(sys.executable)
        print(f"🚀 Chạy từ EXE")
        print(f"📁 EXE directory: {exe_dir}")
        print(f"📁 Temp directory: {script_dir}")
        
        # Output sẽ được tạo tại thư mục chứa EXE
        output_path = os.path.join(exe_dir, "output")
    else:
        # Chạy từ Python script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        print(f"🐍 Chạy từ Python script")
        print(f"📁 Script directory: {script_dir}")
        
        # Output sẽ được tạo tại thư mục script
        output_path = os.path.join(cwd, "output")
    
    print(f"📁 Output sẽ được tạo tại: {output_path}")
    
    # Kiểm tra thư mục output có tồn tại không
    print(f"\n📊 KIỂM TRA THỪ MỤC OUTPUT:")
    
    possible_paths = [
        cwd + "\\output",
        exe_dir + "\\output" if hasattr(sys, '_MEIPASS') else script_dir + "\\output",
        "output",  # relative path
    ]
    
    for path in possible_paths:
        try:
            if os.path.exists(path):
                print(f"✅ Tồn tại: {path}")
                files = os.listdir(path)
                if files:
                    print(f"   📄 Files: {len(files)} files")
                    for f in files[:5]:  # Show first 5 files
                        print(f"      - {f}")
                    if len(files) > 5:
                        print(f"      ... và {len(files) - 5} files khác")
                else:
                    print(f"   📁 Thư mục rỗng")
            else:
                print(f"❌ Không tồn tại: {path}")
        except Exception as e:
            print(f"❌ Lỗi khi check {path}: {e}")
    
    # Hiển thị hướng dẫn
    print(f"\n📋 HƯỚNG DẪN TÌM FILE PDF:")
    if hasattr(sys, '_MEIPASS'):
        print(f"🎯 Khi chạy từ EXE:")
        print(f"   - File PDF sẽ được tạo trong thư mục chứa BrowserAutomation.exe")
        print(f"   - Đường dẫn: [Thư mục chứa EXE]\\output\\")
        print(f"   - Ví dụ: C:\\Downloads\\output\\merged_images_20250901_123456.pdf")
    else:
        print(f"🎯 Khi chạy từ Python:")
        print(f"   - File PDF sẽ được tạo trong thư mục hiện tại")
        print(f"   - Đường dẫn: {output_path}")

if __name__ == "__main__":
    check_output_paths()
