from core.image_viewer import ImageViewer


def test_viewer_creation(qapp):

    viewer = ImageViewer()

    assert viewer._scale_factor == 1.0
    assert viewer._pixmap is None