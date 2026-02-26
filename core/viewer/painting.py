from core.qt import *
from core.viewer.resize import get_rotate_handle_position
from infrastructure.resource_path import resource_path
import math

def paint_viewer(viewer, painter):
    painter.resetTransform()
    painter.fillRect(viewer.rect(), viewer.palette().window())
    if viewer._pixmap is None or viewer._pixmap.isNull():
        return
    painter.translate(viewer._offset)
    painter.scale(viewer._scale_factor, viewer._scale_factor)
    painter.drawPixmap(0, 0, viewer._pixmap)
    for layer in viewer.text_manager.layers:
        painter.save()
        if hasattr(layer, 'rotation_angle') and layer.rotation_angle != 0:
            center = layer.rect.center()
            painter.translate(center)
            painter.rotate(layer.rotation_angle)
            painter.translate(-center)
        painter.setFont(layer.font)
        painter.setOpacity(layer.opacity)
        painter.setPen(layer.color)
        flags = int(layer.alignment | Qt.TextWordWrap)
        text_to_draw = layer.text.upper() if getattr(layer, 'all_caps', False) else layer.text
        painter.drawText(layer.rect, flags, text_to_draw)
        painter.restore()
    selected = viewer.text_manager.get_selected_layer()
    if selected and viewer._show_overlay:
        painter.save()
        rect = selected.rect
        center = rect.center()
        angle = getattr(selected, 'rotation_angle', 0)
        if angle != 0:
            painter.translate(center)
            painter.rotate(angle)
            painter.translate(-center)
        painter.setOpacity(1.0)
        painter.setPen(QPen(Qt.red, 2))
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(rect)
        painter.restore()
        raw_handle = get_rotate_handle_position(rect)
        if angle != 0:
            angle_rad = math.radians(angle)
            dx = raw_handle.x() - center.x()
            dy = raw_handle.y() - center.y()
            rotated_x = center.x() + dx * math.cos(angle_rad) - dy * math.sin(angle_rad)
            rotated_y = center.y() + dx * math.sin(angle_rad) + dy * math.cos(angle_rad)
            rotate_pos = QPointF(rotated_x, rotated_y)
        else:
            rotate_pos = raw_handle
        screen_x = rotate_pos.x() * viewer._scale_factor + viewer._offset.x()
        screen_y = rotate_pos.y() * viewer._scale_factor + viewer._offset.y()
        icon_size = 16
        rotate_icon_path = resource_path('assets/icons/rotate.svg')
        rotate_pixmap = QPixmap(rotate_icon_path)
        if not rotate_pixmap.isNull():
            rotate_pixmap = rotate_pixmap.scaled(icon_size, icon_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            painter.save()
            painter.resetTransform()
            painter.drawPixmap(int(screen_x - icon_size / 2), int(screen_y - icon_size / 2), rotate_pixmap)
            painter.restore()