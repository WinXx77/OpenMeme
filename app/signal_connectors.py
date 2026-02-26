from core.qt import *
from core.search.search_handlers import handle_search_text_changed, handle_result_clicked

def connect_search_signals(main_window):
    main_window._search_input.textChanged.connect(lambda text: handle_search_text_changed(main_window.library, main_window._search_results, text))
    main_window._search_results.itemClicked.connect(lambda item: handle_result_clicked(main_window.library, main_window._workspace, main_window._search_input, main_window._search_results, item))