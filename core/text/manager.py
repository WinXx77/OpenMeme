from core.qt import *
from core.text.layer import TextLayer

class TextManager:

    def __init__(self):
        self.layers = []
        self._active_layer = None

    def add_layer(self, text='Text', rect=None):
        if rect is None:
            rect = QRect(100, 100, 300, 80)
        layer = TextLayer(text=text, rect=rect)
        self.clear_selection()
        layer.selected = True
        self._active_layer = layer
        self.layers.append(layer)
        return layer

    def remove_layer(self, layer):
        if layer in self.layers:
            self.layers.remove(layer)
            if self._active_layer == layer:
                self._active_layer = None

    def clear_selection(self):
        for layer in self.layers:
            layer.selected = False

    def select_layer(self, layer):
        if layer in self.layers:
            self.clear_selection()
            layer.selected = True
            self._active_layer = layer

    def get_selected_layer(self):
        return self._active_layer

    def clear_all(self):
        self.layers.clear()
        self._active_layer = None