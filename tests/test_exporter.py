import pytest
from core.export.exporter import MemeExporter
from core.qt import QPixmap


def test_invalid_format():

    pixmap = QPixmap(100, 100)

    with pytest.raises(ValueError):
        MemeExporter.save_pixmap(pixmap, "test.xyz", "xyz")