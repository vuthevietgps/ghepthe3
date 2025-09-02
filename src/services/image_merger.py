"""
Service để ghép ảnh vào tờ A4
"""
import os
import math
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from datetime import datetime
from typing import List

class ImageMerger:
    def __init__(self):
        self.output_folder = "output"
        os.makedirs(self.output_folder, exist_ok=True)
    
    def calculate_image_size(self) -> tuple:
        """Tính toán kích thước ảnh cho layout 2 cột x 4 hàng với margin và spacing 5mm"""
        # Kích thước A4 trong pixel (300 DPI)
        a4_width_px = int(210 * 300 / 25.4)  # 2480px
        a4_height_px = int(297 * 300 / 25.4)  # 3508px
        
        # Margin và spacing 5mm trong pixel
        margin_px = int(5 * 300 / 25.4)  # 59px
        spacing_px = int(5 * 300 / 25.4)  # 59px (khoảng cách giữa các ảnh)
        
        # Kích thước có thể sử dụng
        usable_width = a4_width_px - (2 * margin_px)  # Trừ margin trái phải
        usable_height = a4_height_px - (2 * margin_px)  # Trừ margin trên dưới
        
        # Kích thước mỗi ảnh (2 cột, 4 hàng)
        # Width: (usable_width - spacing giữa 2 cột) / 2
        img_width = (usable_width - spacing_px) // 2
        
        # Height: (usable_height - spacing giữa 4 hàng) / 4  
        img_height = (usable_height - (3 * spacing_px)) // 4
        
        return img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px
    
    def resize_image(self, image_path: str, target_width: int, target_height: int) -> Image.Image:
        """Resize ảnh về kích thước mong muốn"""
        try:
            with Image.open(image_path) as img:
                # Chuyển về RGB nếu cần
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize ảnh với tỷ lệ phù hợp
                img.thumbnail((target_width, target_height), Image.Resampling.LANCZOS)
                
                # Tạo ảnh mới với kích thước chính xác và nền trắng
                new_img = Image.new('RGB', (target_width, target_height), 'white')
                
                # Căn giữa ảnh đã resize
                x = (target_width - img.width) // 2
                y = (target_height - img.height) // 2
                new_img.paste(img, (x, y))
                
                return new_img
        except Exception as e:
            print(f"Lỗi resize ảnh {image_path}: {e}")
            return None
    
    def create_merged_image(self, image_paths: List[str], output_format: str = 'PNG') -> str:
        """Ghép các ảnh vào tờ A4 (2 cột x 4 hàng) với multiple pages support"""
        if not image_paths:
            return None
        
        # Tính toán kích thước
        img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px = self.calculate_image_size()
        
        # Layout: 8 ảnh mỗi trang
        images_per_page = 8
        total_pages = (len(image_paths) + images_per_page - 1) // images_per_page
        
        print(f"🖼️ Tạo {output_format} với {len(image_paths)} ảnh trên {total_pages} trang...")
        
        if total_pages == 1:
            # Single page - giữ logic cũ
            return self._create_single_page_image(image_paths, output_format, img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px)
        else:
            # Multiple pages - tạo nhiều file
            return self._create_multiple_page_images(image_paths, output_format, img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px, images_per_page)
    
    def _create_single_page_image(self, image_paths, output_format, img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px):
        """Tạo single page image"""
        # Tạo canvas A4
        merged_img = Image.new('RGB', (a4_width_px, a4_height_px), 'white')
        
        # Vị trí bắt đầu
        positions = []
        for row in range(4):
            for col in range(2):
                x = margin_px + col * (img_width + spacing_px)
                y = margin_px + row * (img_height + spacing_px)
                positions.append((x, y))
        
        # Ghép các ảnh
        for i, image_path in enumerate(image_paths[:8]):  # Tối đa 8 ảnh
            if i >= len(positions):
                break
                
            resized_img = self.resize_image(image_path, img_width, img_height)
            if resized_img:
                merged_img.paste(resized_img, positions[i])
        
        # Lưu file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format.upper() == 'PNG':
            output_path = os.path.join(self.output_folder, f"merged_images_{timestamp}.png")
            merged_img.save(output_path, 'PNG', dpi=(300, 300))
            print(f"✅ Đã tạo PNG: {output_path}")
            print(f"📁 Đường dẫn đầy đủ: {os.path.abspath(output_path)}")
        else:
            output_path = os.path.join(self.output_folder, f"merged_images_{timestamp}.pdf")
            merged_img.save(output_path, 'PDF', dpi=(300, 300))
            print(f"✅ Đã tạo PDF: {output_path}")
            print(f"📁 Đường dẫn đầy đủ: {os.path.abspath(output_path)}")
        
        return output_path
    
    def _create_multiple_page_images(self, image_paths, output_format, img_width, img_height, margin_px, spacing_px, a4_width_px, a4_height_px, images_per_page):
        """Tạo multiple page images"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        total_pages = (len(image_paths) + images_per_page - 1) // images_per_page
        
        page_files = []
        
        for page_num in range(total_pages):
            # Ảnh cho trang hiện tại
            start_idx = page_num * images_per_page
            end_idx = min(start_idx + images_per_page, len(image_paths))
            page_images = image_paths[start_idx:end_idx]
            
            print(f"  📃 Trang {page_num + 1}: {len(page_images)} ảnh")
            
            # Tạo canvas cho trang này
            page_img = Image.new('RGB', (a4_width_px, a4_height_px), 'white')
            
            # Vị trí các ảnh
            positions = []
            for row in range(4):
                for col in range(2):
                    x = margin_px + col * (img_width + spacing_px)
                    y = margin_px + row * (img_height + spacing_px)
                    positions.append((x, y))
            
            # Ghép ảnh vào trang
            for i, image_path in enumerate(page_images):
                if i >= len(positions):
                    break
                    
                resized_img = self.resize_image(image_path, img_width, img_height)
                if resized_img:
                    page_img.paste(resized_img, positions[i])
            
            # Lưu trang
            if output_format.upper() == 'PNG':
                page_file = os.path.join(self.output_folder, f"merged_images_{timestamp}_page_{page_num + 1}.png")
                page_img.save(page_file, 'PNG', dpi=(300, 300))
                print(f"✅ PNG file: {os.path.abspath(page_file)}")
            else:
                page_file = os.path.join(self.output_folder, f"merged_images_{timestamp}_page_{page_num + 1}.pdf")
                page_img.save(page_file, 'PDF', dpi=(300, 300))
                print(f"✅ PDF file: {os.path.abspath(page_file)}")
            
            page_files.append(page_file)
        
        print(f"✅ Đã tạo {len(page_files)} file {output_format}")
        
        # Trả về file đầu tiên (hoặc có thể merge thành 1 file)
        return page_files[0] if page_files else None
    
    def create_pdf_with_reportlab(self, image_paths: List[str]) -> str:
        """Tạo PDF bằng reportlab với layout chính xác và multiple pages"""
        if not image_paths:
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(self.output_folder, f"merged_images_{timestamp}.pdf")
        
        # Tạo PDF
        c = canvas.Canvas(output_path, pagesize=A4)
        
        # Kích thước A4
        page_width, page_height = A4
        
        # Margin và spacing 5mm
        margin = 5 * mm
        spacing = 5 * mm
        
        # Kích thước có thể sử dụng
        usable_width = page_width - (2 * margin)
        usable_height = page_height - (2 * margin)
        
        # Kích thước mỗi ảnh (2 cột, 4 hàng)
        img_width = (usable_width - spacing) / 2
        img_height = (usable_height - (3 * spacing)) / 4
        
        # Layout: 2 cột x 4 hàng = 8 ảnh mỗi trang
        images_per_page = 8
        total_pages = (len(image_paths) + images_per_page - 1) // images_per_page
        
        print(f"📄 Tạo PDF với {len(image_paths)} ảnh trên {total_pages} trang...")
        
        for page_num in range(total_pages):
            if page_num > 0:
                c.showPage()  # Tạo trang mới
            
            # Ảnh cho trang hiện tại
            start_idx = page_num * images_per_page
            end_idx = min(start_idx + images_per_page, len(image_paths))
            page_images = image_paths[start_idx:end_idx]
            
            print(f"  📃 Trang {page_num + 1}: {len(page_images)} ảnh")
            
            # Vị trí các ảnh trên trang
            positions = []
            for row in range(4):
                for col in range(2):
                    x = margin + col * (img_width + spacing)
                    y = page_height - margin - (row + 1) * img_height - row * spacing
                    positions.append((x, y, img_width, img_height))
            
            # Thêm các ảnh vào trang
            for i, image_path in enumerate(page_images):
                if i >= len(positions):
                    break
                
                try:
                    x, y, w, h = positions[i]
                    c.drawImage(image_path, x, y, width=w, height=h, preserveAspectRatio=True)
                    print(f"    ✓ Thêm ảnh {i + 1}: {os.path.basename(image_path)}")
                except Exception as e:
                    print(f"    ✗ Lỗi thêm ảnh {image_path}: {e}")
            
            # Thêm thông tin trang (footer)
            c.setFont("Helvetica", 8)
            footer_text = f"Trang {page_num + 1}/{total_pages} - Tổng {len(image_paths)} ảnh"
            text_width = c.stringWidth(footer_text, "Helvetica", 8)
            c.drawString((page_width - text_width) / 2, margin / 2, footer_text)
        
        c.save()
        
        # Hiển thị đường dẫn đầy đủ cho user
        full_path = os.path.abspath(output_path)
        print(f"✅ Đã tạo PDF: {output_path}")
        print(f"📁 Đường dẫn đầy đủ: {full_path}")
        print(f"📊 Thống kê: {len(image_paths)} ảnh, {total_pages} trang")
        
        return output_path
    
    def merge_images(self, image_paths: List[str], output_format: str = 'PDF') -> str:
        """Ghép ảnh theo format được chọn"""
        if output_format.upper() == 'PDF':
            return self.create_pdf_with_reportlab(image_paths)
        else:
            return self.create_merged_image(image_paths, output_format)
