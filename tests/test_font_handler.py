from core.font_handler import populate_font_combo
from core.qt import QComboBox


def test_populate_font_combo(qapp):

    combo = QComboBox()

    populate_font_combo(combo)

    assert combo.count() > 0