from core.qt import *

class MemeExporter:
    SUPPORTED_FORMATS = ['png', 'jpg', 'jpeg', 'webp']

    @staticmethod
    def save_pixmap(pixmap: QPixmap, file_path: str, fmt: str):
        fmt = fmt.lower()
        if fmt not in MemeExporter.SUPPORTED_FORMATS:
            raise ValueError('Unsupported format')
        success = pixmap.save(file_path, fmt.upper(), quality=100)
        if not success:
            raise RuntimeError('Failed to save image')

    @staticmethod
    def copy_to_clipboard(pixmap: QPixmap):
        clipboard = QApplication.clipboard()
        clipboard.setPixmap(pixmap)