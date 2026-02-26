from core.qt import *

def fit_text_to_rect(layer, min_size=1, max_size=500):
    if not layer.text:
        return
    rect = layer.rect
    if not isinstance(rect, QRect):
        rect = QRect(int(rect.x()), int(rect.y()), int(rect.width()), int(rect.height()))
    if rect.width() <= 0 or rect.height() <= 0:
        return
    base_font = QFont(layer.font)
    low = min_size
    high = max_size
    best_size = base_font.pointSize()
    while low <= high:
        mid = (low + high) // 2
        test_font = QFont(base_font)
        test_font.setPointSize(mid)
        metrics = QFontMetrics(test_font)
        display_text = layer.text.upper() if getattr(layer, 'all_caps', False) else layer.text
        layout_rect = QRect(0, 0, rect.width(), rect.height())
        text_rect = metrics.boundingRect(layout_rect, int(layer.alignment | Qt.TextWordWrap), display_text)
        if text_rect.width() <= rect.width() and text_rect.height() <= rect.height():
            best_size = mid
            low = mid + 1
        else:
            high = mid - 1
    final_font = QFont(base_font)
    final_font.setPointSize(best_size)
    layer.font = final_font