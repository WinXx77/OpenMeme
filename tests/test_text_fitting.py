from core.text.layer import TextLayer
from core.text.fitting import fit_text_to_rect


def test_fit_text_changes_font_size():

    layer = TextLayer("Hello World")

    original = layer.font.pointSize()

    fit_text_to_rect(layer)

    assert layer.font.pointSize() > 0
    assert layer.font.pointSize() != original