from core.qt import *
from pathlib import Path

def handle_search_text_changed(library, search_results_widget, text: str):
    search_results_widget.clear()
    if not text.strip():
        search_results_widget.hide()
        return
    results = library.search_by_title(text)
    if not results:
        search_results_widget.hide()
        return
    for r in results:
        title = r.get('title', 'Unknown')
        item = QListWidgetItem(title)
        thumb_path = r.get('thumbnail')
        if thumb_path and Path(thumb_path).exists():
            pixmap = QPixmap(thumb_path).scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            item.setIcon(QIcon(pixmap))
        search_results_widget.addItem(item)
    if search_results_widget.count() > 0:
        search_results_widget.show()
    else:
        search_results_widget.hide()

def handle_result_clicked(library, workspace, search_box, search_results_widget, item):
    title = item.text()
    template = library.templates.get(title.lower()) or library.templates.get(title)
    if template:
        if hasattr(template, 'file_path'):
            workspace.load_image(template.file_path)
        elif hasattr(template, 'path'):
            workspace.load_image(template.path)
    blocker = QSignalBlocker(search_box)
    search_box.setText(title)
    del blocker
    search_results_widget.clear()
    search_results_widget.hide()

def setup_search_signals(self, library, workspace):
    self._search_input.textChanged.connect(lambda text: handle_search_text_changed(library, self._search_results, text))
    self._search_results.itemClicked.connect(lambda item: handle_result_clicked(library, workspace, self._search_input, self._search_results, item))