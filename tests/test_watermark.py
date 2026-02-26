from core.export.watermark import WatermarkManager
from core.qt import QImage, QPainter, QRect


def test_watermark_draw(qapp):

    manager = WatermarkManager()

    image = QImage(500, 500, QImage.Format_ARGB32)

    painter = QPainter(image)

    manager.draw_watermark(painter, QRect(0, 0, 500, 500))

    painter.end()

    assert True