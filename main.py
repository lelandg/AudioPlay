#!/usr/bin/env python3
"""AudioPlay - System tray audio looper."""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from tray_app import TrayApp


def main():
    """Main entry point."""
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setApplicationName("AudioPlay")

    tray = TrayApp()
    tray.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
