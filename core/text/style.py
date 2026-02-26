from core.qt import *
from core.text.fitting import fit_text_to_rect

def set_bold(layer, enabled: bool):
    font = QFont(layer.font)
    font.setBold(enabled)
    layer.font = font
    fit_text_to_rect(layer)

def set_italic(layer, enabled: bool):
    font = QFont(layer.font)
    font.setItalic(enabled)
    layer.font = font
    fit_text_to_rect(layer)

def set_all_caps(layer, enabled: bool):
    layer.all_caps = enabled
    fit_text_to_rect(layer)