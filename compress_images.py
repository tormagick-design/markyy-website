#!/usr/bin/env python3
from PIL import Image
import os

def compress_image(input_path, output_path, quality=85, max_width=None):
    try:
        img = Image.open(input_path)
        
        if max_width and img.width > max_width:
            ratio = max_width / img.width
            new_height = int(img.height * ratio)
            img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
        
        if img.mode in ('RGBA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[3] if 'A' in img.mode else None)
            img = background
        
        img.save(output_path, 'JPEG', quality=quality, optimize=True)
        print(f"压缩成功: {input_path} -> {output_path}")
        return True
    except Exception as e:
        print(f"压缩失败 {input_path}: {e}")
        return False

def main():
    images_dir = 'images'
    images_to_compress = [
        ('图片11.png', '图片11.jpg', 80, 1920),
        ('图片12.png', '图片12.jpg', 80, 1920),
        ('公司.png', '公司.jpg', 85, 1280),
        ('微信图片_20260408174657_48_28.jpg', '微信图片_20260408174657_48_28_compressed.jpg', 75, 1280),
    ]
    
    for input_name, output_name, quality, max_width in images_to_compress:
        input_path = os.path.join(images_dir, input_name)
        output_path = os.path.join(images_dir, output_name)
        
        if os.path.exists(input_path):
            compress_image(input_path, output_path, quality, max_width)
            
            original_size = os.path.getsize(input_path)
            if os.path.exists(output_path):
                new_size = os.path.getsize(output_path)
                reduction = (1 - new_size / original_size) * 100
                print(f"  原始: {original_size / 1024 / 1024:.2f}MB, 压缩后: {new_size / 1024 / 1024:.2f}MB, 减少: {reduction:.1f}%")
        else:
            print(f"文件不存在: {input_path}")

if __name__ == '__main__':
    main()
