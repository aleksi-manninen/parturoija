"""Standalone launcher for the PyInstaller-bundled macOS app.

Launches FastAPI server with the React YDS frontend and opens the browser.
"""

from __future__ import annotations

import sys
import webbrowser
from threading import Timer


def main() -> None:
    import uvicorn

    from anonymisointi.api.main import create_app

    host = "127.0.0.1"
    port = 8000
    app = create_app()

    # Open browser after a short delay to let the server start
    Timer(1.5, lambda: webbrowser.open(f"http://{host}:{port}")).start()

    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()
