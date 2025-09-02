"""
Test script để kiểm tra error handling và thống kê
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def analyze_download_folder():
    """Phân tích thư mục download"""
    print("🔍 Phân tích thư mục downloads...")
    
    download_folder = "downloads/2025-09-01"
    if not os.path.exists(download_folder):
        print("❌ Không có thư mục downloads")
        return
    
    files = os.listdir(download_folder)
    images = [f for f in files if f.endswith(('.jpg', '.png'))]
    
    print(f"📁 Thư mục: {download_folder}")
    print(f"📸 Tổng số file ảnh: {len(images)}")
    
    # Phân tích theo tài khoản
    accounts = {}
    for img in images:
        account = img.split('_')[0]  # Lấy phần trước dấu _
        if account not in accounts:
            accounts[account] = []
        accounts[account].append(img)
    
    print(f"👥 Số tài khoản unique: {len(accounts)}")
    print(f"📊 Chi tiết theo tài khoản:")
    
    for account, files in accounts.items():
        print(f"  • {account}: {len(files)} ảnh")
        if len(files) > 1:
            print(f"    ⚠️ Duplicate downloads: {', '.join(files)}")
    
    # Kiểm tra kích thước file
    print(f"\n📏 Kiểm tra kích thước file:")
    total_size = 0
    invalid_files = []
    
    for img in images[:10]:  # Kiểm tra 10 file đầu
        filepath = os.path.join(download_folder, img)
        size = os.path.getsize(filepath)
        total_size += size
        
        if size < 1024:  # < 1KB
            invalid_files.append((img, size))
        
        print(f"  • {img}: {size:,} bytes")
    
    if invalid_files:
        print(f"⚠️ File có vấn đề (< 1KB):")
        for img, size in invalid_files:
            print(f"  ❌ {img}: {size} bytes")
    
    avg_size = total_size / min(len(images), 10)
    print(f"📊 Kích thước trung bình: {avg_size:,.0f} bytes")
    
    return len(accounts), len(images)

def analyze_output_folder():
    """Phân tích thư mục output"""
    print(f"\n🖼️ Phân tích thư mục output...")
    
    output_folder = "output"
    if not os.path.exists(output_folder):
        print("❌ Không có thư mục output")
        return
    
    files = os.listdir(output_folder)
    pdfs = [f for f in files if f.endswith('.pdf')]
    pngs = [f for f in files if f.endswith('.png')]
    
    print(f"📁 Thư mục: {output_folder}")
    print(f"📄 File PDF: {len(pdfs)}")
    print(f"🖼️ File PNG: {len(pngs)}")
    
    for pdf in pdfs[-3:]:  # 3 file mới nhất
        filepath = os.path.join(output_folder, pdf)
        size = os.path.getsize(filepath)
        print(f"  • {pdf}: {size:,} bytes")
    
    for png in pngs[-3:]:  # 3 file mới nhất
        filepath = os.path.join(output_folder, png)
        size = os.path.getsize(filepath)
        print(f"  • {png}: {size:,} bytes")

def generate_test_report():
    """Tạo báo cáo test"""
    print("="*60)
    print("📋 BÁO CÁO PHÂN TÍCH VẤN ĐỀ")
    print("="*60)
    
    unique_accounts, total_images = analyze_download_folder()
    analyze_output_folder()
    
    print(f"\n🎯 Kết luận:")
    
    if unique_accounts and total_images:
        if total_images > unique_accounts:
            print(f"⚠️ Phát hiện duplicate downloads:")
            print(f"  - {unique_accounts} tài khoản unique")
            print(f"  - {total_images} ảnh total")
            print(f"  - Tỷ lệ duplicate: {((total_images - unique_accounts) / total_images * 100):.1f}%")
        else:
            print(f"✅ Downloads normal:")
            print(f"  - {unique_accounts} tài khoản")
            print(f"  - {total_images} ảnh")
    
    print(f"\n💡 Khuyến nghị cải tiến:")
    print(f"  1. ✅ Đã cải thiện error handling")
    print(f"  2. ✅ Đã thêm timeout và retry logic")
    print(f"  3. ✅ Đã cải thiện thống kê chi tiết")
    print(f"  4. ✅ Đã thêm validation kích thước file")
    print(f"  5. ✅ Đã cải thiện hiển thị lỗi trong UI")
    
    print(f"\n🚀 Test với phiên bản mới:")
    print(f"  1. Chạy: python main.py")
    print(f"  2. Nhập 5-10 tài khoản test")
    print(f"  3. Bấm 'Thực thi' và theo dõi:")
    print(f"     - Ô Success: accounts thành công")
    print(f"     - Ô Failed: accounts thất bại + lý do")
    print(f"     - Status: log chi tiết từng bước")
    print(f"  4. Kiểm tra số ảnh ghép = số accounts thành công")

if __name__ == "__main__":
    generate_test_report()
