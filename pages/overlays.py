def dismiss_overlays(page):
    """Close an ad or pop-up overlay if one is showing, so it cannot block the next click.

    Does nothing when no overlay is present, and never fails the test.
    """
    try:
        page.keyboard.press("Escape")
    except Exception:
        pass

    close_button = page.get_by_text("Close", exact=True)
    try:
        if close_button.first.is_visible(timeout=1000):
            close_button.first.click(timeout=2000)
    except Exception:
        pass
