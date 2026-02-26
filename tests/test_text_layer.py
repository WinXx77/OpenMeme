import pytest
from core.text.layer import TextLayer
from core.qt import QRect


def test_text_layer_defaults():

    layer = TextLayer()

    assert layer.text == "Text"
    assert layer.rect.width() == 300
    assert layer.rect.height() == 80
    assert layer.rotation_angle == 0.0
    assert layer.visible is True


def test_move_to():

    layer = TextLayer()

    layer.move_to(50, 60)

    assert layer.rect.x() == 50
    assert layer.rect.y() == 60


def test_resize():

    layer = TextLayer()

    layer.resize(200, 100)

    assert layer.rect.width() == 200
    assert layer.rect.height() == 100


def test_rotation_wrap():

    layer = TextLayer()

    layer.set_rotation(370)

    assert layer.rotation_angle == 10