from core.search.search_handlers import handle_search_text_changed
from core.qt import QListWidget


class DummyLibrary:

    def search_by_title(self, text):

        return [{"title": "Test Meme"}]


def test_search_handler(qapp):

    widget = QListWidget()

    lib = DummyLibrary()

    handle_search_text_changed(lib, widget, "test")

    assert widget.count() == 1