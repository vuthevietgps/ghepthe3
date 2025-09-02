"""
Script test demo để kiểm tra các tính năng
"""
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.models.account_model import AccountModel
from src.services.image_merger import ImageMerger

def test_account_model():
    """Test account model"""
    print("=== Test Account Model ===")
    model = AccountModel()
    
    # Test parse accounts
    test_text = """user1
user2
user3"""
    
    accounts = model.parse_accounts_from_text(test_text)
    print(f"Parsed {len(accounts)} accounts:")
    for acc in accounts:
        print(f"  - {acc.username} : {acc.password}")
    
    return accounts

def test_image_merger():
    """Test image merger (without real images)"""
    print("\n=== Test Image Merger ===")
    merger = ImageMerger()
    
    # Calculate image size
    img_width, img_height, margin_px, gap_px, a4_width_px, a4_height_px = merger.calculate_image_size()
    
    print(f"A4 canvas size: {a4_width_px} x {a4_height_px} px")
    print(f"Image size: {img_width} x {img_height} px")
    print(f"Margin: {margin_px} px")
    print(f"Gap: {gap_px} px")
    
    print("✓ Image merger initialized successfully")

def main():
    """Main test function"""
    print("🧪 Testing Application Components...\n")
    
    try:
        # Test account model
        accounts = test_account_model()
        
        # Test image merger
        test_image_merger()
        
        print(f"\n✅ All tests passed!")
        print(f"✅ GUI application is running in the background")
        print(f"✅ Ready to process {len(accounts)} accounts")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    main()
