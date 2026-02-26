from core.qt import *
from core.viewer.resize import ResizeMode

def get_cursor_for_mode(mode):
    cursor_map = {ResizeMode.LEFT: Qt.SizeHorCursor, ResizeMode.RIGHT: Qt.SizeHorCursor, ResizeMode.TOP: Qt.SizeVerCursor, ResizeMode.BOTTOM: Qt.SizeVerCursor, ResizeMode.TOP_LEFT: Qt.SizeFDiagCursor, ResizeMode.BOTTOM_RIGHT: Qt.SizeFDiagCursor, ResizeMode.TOP_RIGHT: Qt.SizeBDiagCursor, ResizeMode.BOTTOM_LEFT: Qt.SizeBDiagCursor, ResizeMode.ROTATE: Qt.OpenHandCursor}
    return cursor_map.get(mode, Qt.ArrowCursor)