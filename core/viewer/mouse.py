from core.qt import *
from math import atan2, degrees
from core.viewer.resize import ResizeMode, get_resize_mode
from core.viewer.cursor import get_cursor_for_mode
from core.viewer.drag import apply_drag
from core.viewer.transform import map_to_unrotated

class ViewerMouseController:

    def __init__(self, viewer):
        self.viewer = viewer

    def mouse_press(self, event: QMouseEvent):
        viewer = self.viewer
        if viewer._pixmap is None or viewer._pixmap.isNull():
            return
        if event.button() == Qt.LeftButton:
            image_pos = QPointF(viewer._to_image_coordinates(event.pos()))
            if image_pos.x() < 0 or image_pos.y() < 0 or image_pos.x() > viewer._pixmap.width() or (image_pos.y() > viewer._pixmap.height()):
                viewer._show_overlay = False
            else:
                viewer._show_overlay = True
            viewer.update()
            viewer._drag_offset = None
            viewer._resize_mode = ResizeMode.NONE
            viewer._resize_start_rect = None
            viewer._rotating = False
            for layer in reversed(viewer.text_manager.layers):
                rect = QRectF(layer.rect)
                center = rect.center()
                local_pos = map_to_unrotated(image_pos, center, layer.rotation_angle)
                resize_mode = get_resize_mode(rect, local_pos, viewer._resize_margin)
                if resize_mode == ResizeMode.ROTATE:
                    viewer.text_manager.select_layer(layer)
                    viewer._rotating = True
                    viewer._resize_mode = ResizeMode.ROTATE
                    dx = image_pos.x() - center.x()
                    dy = image_pos.y() - center.y()
                    viewer._rotation_start_vector = (dx, dy)
                    viewer._rotation_start_angle = layer.rotation_angle
                    return
                if resize_mode != ResizeMode.NONE:
                    viewer.text_manager.select_layer(layer)
                    viewer._resize_mode = resize_mode
                    viewer._resize_start_rect = QRectF(rect)
                    return
                if rect.contains(local_pos):
                    viewer.text_manager.select_layer(layer)
                    top_left = rect.topLeft()
                    viewer._drag_offset = QPointF(local_pos.x() - top_left.x(), local_pos.y() - top_left.y())
                    return
            viewer._drag_pos = event.pos()

    def mouse_move(self, event: QMouseEvent):
        viewer = self.viewer
        selected_layer = viewer.text_manager.get_selected_layer()
        image_pos = QPointF(viewer._to_image_coordinates(event.pos()))
        if selected_layer:
            rect = QRectF(selected_layer.rect)
            center = rect.center()
            local_pos = map_to_unrotated(image_pos, center, selected_layer.rotation_angle)
        else:
            local_pos = image_pos
        if selected_layer is not None and viewer._rotating:
            dx = image_pos.x() - center.x()
            dy = image_pos.y() - center.y()
            start_dx, start_dy = viewer._rotation_start_vector
            angle1 = degrees(atan2(start_dy, start_dx))
            angle2 = degrees(atan2(dy, dx))
            delta_angle = angle2 - angle1
            selected_layer.rotation_angle = viewer._rotation_start_angle + delta_angle
            viewer.update()
            return
        if selected_layer is not None and viewer._resize_mode != ResizeMode.NONE and (viewer._resize_mode != ResizeMode.ROTATE):
            viewer._apply_resize(selected_layer, local_pos)
            return
        if selected_layer is not None and viewer._drag_offset is not None:
            apply_drag(selected_layer, local_pos, viewer._drag_offset, viewer._pixmap)
            viewer.update()
            return
        if selected_layer is not None:
            rect = QRectF(selected_layer.rect)
            mode = get_resize_mode(rect, local_pos, viewer._resize_margin)
            viewer.setCursor(get_cursor_for_mode(mode))
        else:
            viewer.setCursor(Qt.ArrowCursor)
        if viewer._drag_pos is not None:
            delta_x = event.pos().x() - viewer._drag_pos.x()
            delta_y = event.pos().y() - viewer._drag_pos.y()
            viewer._offset.setX(viewer._offset.x() + delta_x)
            viewer._offset.setY(viewer._offset.y() + delta_y)
            viewer._drag_pos = event.pos()
            viewer.update()

    def mouse_release(self, event: QMouseEvent):
        viewer = self.viewer
        if event.button() == Qt.LeftButton:
            viewer._resize_mode = ResizeMode.NONE
            viewer._resize_start_rect = None
            viewer._drag_pos = None
            viewer._drag_offset = None
            viewer._rotating = False