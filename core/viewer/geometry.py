from core.qt import *

def apply_resize(layer, resize_mode, start_rect, image_pos, pixmap):
    rect = QRectF(start_rect)
    x = image_pos.x()
    y = image_pos.y()
    min_size = 20.0
    if resize_mode == 1:
        rect.setLeft(min(x, rect.right() - min_size))
    elif resize_mode == 2:
        rect.setRight(max(x, rect.left() + min_size))
    elif resize_mode == 3:
        rect.setTop(min(y, rect.bottom() - min_size))
    elif resize_mode == 4:
        rect.setBottom(max(y, rect.top() + min_size))
    elif resize_mode == 5:
        rect.setLeft(min(x, rect.right() - min_size))
        rect.setTop(min(y, rect.bottom() - min_size))
    elif resize_mode == 6:
        rect.setRight(max(x, rect.left() + min_size))
        rect.setTop(min(y, rect.bottom() - min_size))
    elif resize_mode == 7:
        rect.setLeft(min(x, rect.right() - min_size))
        rect.setBottom(max(y, rect.top() + min_size))
    elif resize_mode == 8:
        rect.setRight(max(x, rect.left() + min_size))
        rect.setBottom(max(y, rect.top() + min_size))
    if pixmap:
        rect.setLeft(max(0.0, rect.left()))
        rect.setTop(max(0.0, rect.top()))
        rect.setRight(min(pixmap.width(), rect.right()))
        rect.setBottom(min(pixmap.height(), rect.bottom()))
    layer.rect = rect