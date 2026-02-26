def apply_drag(layer, image_pos, drag_offset, pixmap):
    new_x = image_pos.x() - drag_offset.x()
    new_y = image_pos.y() - drag_offset.y()
    rect = layer.rect
    img_w = pixmap.width()
    img_h = pixmap.height()
    new_x = max(0, min(new_x, img_w - rect.width()))
    new_y = max(0, min(new_y, img_h - rect.height()))
    rect.moveTo(int(new_x), int(new_y))