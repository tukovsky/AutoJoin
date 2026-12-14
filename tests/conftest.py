import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

if importlib.util.find_spec("tkinter") is None:
    for name in ("tkinter", "tkinter.ttk", "tkinter.messagebox", "tkinter.filedialog", "tkinter.simpledialog"):
        sys.modules[name] = MagicMock()

import pytest


@pytest.fixture(autouse=True)
def russian_language():
    # App() picks the system language on load; on an English CI runner that leaked "en" into later tests
    import app

    app.LANG = "ru"
    yield
    app.LANG = "ru"
