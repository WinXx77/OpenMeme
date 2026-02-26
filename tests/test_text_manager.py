from core.text.manager import TextManager


def test_add_layer():

    manager = TextManager()

    layer = manager.add_layer("Hello")

    assert layer in manager.layers
    assert layer.selected is True
    assert manager.get_selected_layer() == layer


def test_remove_layer():

    manager = TextManager()

    layer = manager.add_layer("Hello")

    manager.remove_layer(layer)

    assert layer not in manager.layers
    assert manager.get_selected_layer() is None


def test_clear_all():

    manager = TextManager()

    manager.add_layer("A")
    manager.add_layer("B")

    manager.clear_all()

    assert len(manager.layers) == 0