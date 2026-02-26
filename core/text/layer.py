from core.qt import *

class TextLayer:

    def __init__(self, text='Text', rect: QRect=None):
        self.text = text
        self.rect = rect if rect else QRect(100, 100, 300, 80)
        self.rotation_angle = 0.0
        self.font = QFont('Impact', 32)
        self.base_font_size = self.font.pointSize()
        self.color = QColor('white')
        self.opacity = 1.0
        self.alignment = Qt.AlignCenter
        self.shadow = False
        self.shadow_color = QColor('black')
        self.outline = False
        self.outline_color = QColor('black')
        self.outline_width = 2
        self.selected = False
        self.all_caps = False
        self.visible = True

    def set_font_style(self, bold=False, italic=False, underline=False):
        self.font.setBold(bold)
        self.font.setItalic(italic)
        self.font.setUnderline(underline)

    def move_to(self, x: int, y: int):
        self.rect.moveTo(x, y)

    def resize(self, width: int, height: int):
        self.rect.setWidth(width)
        self.rect.setHeight(height)

    def set_rotation(self, angle: float):
        self.rotation_angle = angle % 360