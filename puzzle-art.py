import cv2
import numpy as np
from PIL import Image

def apply_mask(image_path, mask_path, output_path, position=(0,0), scale=1.0):
    # Load ảnh gốc
    img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    h, w = img.shape[:2]
    
    # Load mask (ảnh con vật, trắng đen hoặc RGBA)
    mask = cv2.imread(mask_path, cv2.IMREAD_UNCHANGED)
    mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY) if mask.shape[2] == 3 else mask[:,:,3]

    # Resize mask theo scale
    mask = cv2.resize(mask, (int(mask.shape[1]*scale), int(mask.shape[0]*scale)))
    
    # Tạo canvas trắng
    piece = np.zeros((h, w, 4), dtype=np.uint8)
    
    # Vị trí đặt mask
    x, y = position
    mh, mw = mask.shape
    roi = img[y:y+mh, x:x+mw]
    
    # Áp mask để lấy phần ảnh
    roi_piece = cv2.bitwise_and(roi, roi, mask=mask)
    
    # Đặt kết quả lên canvas
    piece[y:y+mh, x:x+mw, :3] = roi_piece
    piece[y:y+mh, x:x+mw, 3] = mask  # kênh alpha

    # Lưu file PNG trong suốt
    cv2.imwrite(output_path, piece)

# Ví dụ: cắt ảnh thành mảnh hình con mèo
apply_mask("butterfly.webp", "cat_mask.webp", "piece_cat.png", position=(200,150), scale=0.5)

