from core.text.layer import TextLayer
from core.text.style import set_bold, set_italic, set_all_caps


def test_set_bold():

    layer = TextLayer()

    set_bold(layer, True)

    assert layer.font.bold() is True


def test_set_italic():

    layer = TextLayer()

    set_italic(layer, True)

    assert layer.font.italic() is True


def test_set_all_caps():

    layer = TextLayer()

    set_all_caps(layer, True)

    assert layer.all_caps is True