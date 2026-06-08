"""Stub — browser connect not used."""

DEFAULT_BROWSER_CDP_URL = "http://localhost:9222"

def is_browser_debug_ready(*a, **kw):
    return False

def manual_chrome_debug_command(*a, **kw):
    return ""

def try_launch_chrome_debug(*a, **kw):
    return False
