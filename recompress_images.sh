#!/bin/bash

cd "$(dirname "$0")"

IMAGES_DIR="images"
ORIGINAL_DIR="images/original"

echo "重新压缩图片（保持原始比例）..."
echo "======================================"

compress_png_to_jpg() {
    local input_file="$1"
    local output_file="$2"
    local quality="$3"
    
    if [ -f "$input_file" ]; then
        echo "处理: $input_file"
        
        original_size=$(ls -lh "$input_file" | awk '{print $5}')
        
        sips -s format jpeg -s formatOptions "$quality" "$input_file" --out "$output_file" > /dev/null 2>&1
        
        new_size=$(ls -lh "$output_file" | awk '{print $5}')
        echo "  原始: $original_size → 压缩后: $new_size"
    else
        echo "文件不存在: $input_file"
    fi
}

compress_png_to_jpg "$ORIGINAL_DIR/图片11.png" "$IMAGES_DIR/图片11.jpg" 80
compress_png_to_jpg "$ORIGINAL_DIR/图片12.png" "$IMAGES_DIR/图片12.jpg" 80
compress_png_to_jpg "$ORIGINAL_DIR/公司.png" "$IMAGES_DIR/公司.jpg" 85

echo "======================================"
echo "重新压缩完成！保持原始比例。"
