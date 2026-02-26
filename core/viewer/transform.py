from core.qt import *
from math import radians, cos, sin

def map_to_unrotated(point, center, angle_degrees):
    point = QPointF(point)
    center = QPointF(center)
    if angle_degrees == 0:
        return point
    angle = radians(-angle_degrees)
    dx = point.x() - center.x()
    dy = point.y() - center.y()
    rotated_x = dx * cos(angle) - dy * sin(angle)
    rotated_y = dx * sin(angle) + dy * cos(angle)
    return QPointF(rotated_x + center.x(), rotated_y + center.y())