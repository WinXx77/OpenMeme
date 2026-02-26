import json
import tempfile

from core.library.meme_library import MemeLibrary


def test_library_load_and_search():

    data = [
        {"title": "Drake", "path": "drake.png", "tags": ["reaction"]}
    ]

    with tempfile.NamedTemporaryFile(mode="w", delete=False) as f:

        json.dump(data, f)

        path = f.name

    library = MemeLibrary(path)

    results = library.search_by_title("drake")

    assert len(results) == 1
    assert results[0]["title"] == "Drake"