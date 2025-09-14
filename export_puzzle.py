import cv2
import numpy as np

def apply_mask(image_path, mask_path, output_path, position=(0,0), scale=1.0):
    img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    h, w = img.shape[:2]
    mask = cv2.imread(mask_path, cv2.IMREAD_UNCHANGED)
    mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY) if mask.shape[2] == 3 else mask[:,:,3]
    mask = cv2.resize(mask, (int(mask.shape[1]*scale), int(mask.shape[0]*scale)))
    piece = np.zeros((h, w, 4), dtype=np.uint8)
    x, y = position
    mh, mw = mask.shape
    roi = img[y:y+mh, x:x+mw]
    roi_piece = cv2.bitwise_and(roi, roi, mask=mask)
    piece[y:y+mh, x:x+mw, :3] = roi_piece
    piece[y:y+mh, x:x+mw, 3] = mask
    cv2.imwrite(output_path, piece)

# Danh sách các mask và vị trí
puzzle_pieces = [
    {"mask": "cat_mask.webp", "pos": (200,150), "scale": 0.5, "out": "piece_cat.png"},
    # {"mask": "dog_mask.webp", "pos": (400,100), "scale": 0.6, "out": "piece_dog.png"},
    # Thêm các mảnh khác ở đây
]

for piece in puzzle_pieces:
    apply_mask("butterfly.webp", piece["mask"], piece["out"], position=piece["pos"], scale=piece["scale"])