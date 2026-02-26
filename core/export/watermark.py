from core.qt import *

class WatermarkConfig:

    def __init__(self):
        self.mode = 'default'
        self.custom_text = ''
        self.position = 'bottom_right'

class WatermarkManager:

    def __init__(self):
        self.config = WatermarkConfig()

    def draw_watermark(self, painter: QPainter, image_rect: QRect):
        cfg = self.config
        if cfg.mode == 'none':
            return
        text = 'OpenMeme' if cfg.mode == 'default' else cfg.custom_text
        if not text:
            return
        painter.save()
        image_width = image_rect.width()
        image_height = image_rect.height()
        dynamic_font_size = max(12, int(image_width * 0.04))
        font = QFont('Arial', dynamic_font_size)
        painter.setFont(font)
        painter.setOpacity(1.0)
        painter.setPen(QColor(255, 255, 255))
        metrics = painter.fontMetrics()
        text_width = metrics.horizontalAdvance(text)
        text_height = metrics.height()
        margin = int(image_width * 0.03)
        if cfg.position == 'bottom_right':
            x = image_width - text_width - margin
            y = image_height - margin
        elif cfg.position == 'bottom_left':
            x = margin
            y = image_height - margin
        elif cfg.position == 'top_left':
            x = margin
            y = margin + text_height
        else:
            x = image_width - text_width - margin
            y = margin + text_height
        painter.drawText(x, y, text)
        painter.restore()