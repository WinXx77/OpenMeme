from core.qt import *
from math import hypot

class ResizeMode:
    NONE = 0
    LEFT = 1
    RIGHT = 2
    TOP = 3
    BOTTOM = 4
    TOP_LEFT = 5
    TOP_RIGHT = 6
    BOTTOM_LEFT = 7
    BOTTOM_RIGHT = 8
    ROTATE = 9

def get_rotate_handle_position(rect: QRectF, offset: float=25.0) -> QPointF:
    center_x = rect.center().x()
    bottom_y = rect.bottom() + offset
    return QPointF(center_x, bottom_y)

def is_point_in_circle(point: QPointF, center: QPointF, radius: float) -> bool:
    return hypot(point.x() - center.x(), point.y() - center.y()) <= radius

def get_resize_mode(rect: QRectF, pos: QPointF, margin: float):
    rect = QRectF(rect)
    pos = QPointF(pos)
    rotate_center = get_rotate_handle_position(rect)
    if is_point_in_circle(pos, rotate_center, margin):
        return ResizeMode.ROTATE
    expanded = rect.adjusted(-margin, -margin, margin, margin)
    if not expanded.contains(pos):
        return ResizeMode.NONE
    left = abs(pos.x() - rect.left()) <= margin
    right = abs(pos.x() - rect.right()) <= margin
    top = abs(pos.y() - rect.top()) <= margin
    bottom = abs(pos.y() - rect.bottom()) <= margin
    if left and top:
        return ResizeMode.TOP_LEFT
    if right and top:
        return ResizeMode.TOP_RIGHT
    if left and bottom:
        return ResizeMode.BOTTOM_LEFT
    if right and bottom:
        return ResizeMode.BOTTOM_RIGHT
    if left:
        return ResizeMode.LEFT
    if right:
        return ResizeMode.RIGHT
    if top:
        return ResizeMode.TOP
    if bottom:
        return ResizeMode.BOTTOM
    return ResizeMode.NONE