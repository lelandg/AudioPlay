"""System tray application for AudioPlay."""

from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon, QPixmap, QPainter, QColor, QFont
from PySide6.QtWidgets import (
    QSystemTrayIcon,
    QMenu,
    QWidgetAction,
    QSlider,
    QWidget,
    QHBoxLayout,
    QLabel,
    QFileDialog,
    QApplication,
)

from audio_player import AudioPlayer
from settings import SettingsManager
import startup


class VolumeWidget(QWidget):
    """Widget containing a volume slider for the menu."""

    def __init__(self, player: AudioPlayer, settings: SettingsManager, parent=None):
        super().__init__(parent)
        self._player = player
        self._settings = settings

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)

        self._label = QLabel("Vol:")
        layout.addWidget(self._label)

        self._slider = QSlider(Qt.Orientation.Horizontal)
        self._slider.setRange(0, 100)
        self._slider.setValue(settings.volume)
        self._slider.setFixedWidth(120)
        self._slider.valueChanged.connect(self._on_volume_changed)
        layout.addWidget(self._slider)

        self._value_label = QLabel(f"{settings.volume}%")
        self._value_label.setFixedWidth(35)
        layout.addWidget(self._value_label)

    def _on_volume_changed(self, value: int) -> None:
        self._player.set_volume(value)
        self._settings.volume = value
        self._value_label.setText(f"{value}%")


class TrayApp:
    """Main system tray application."""

    def __init__(self):
        self._settings = SettingsManager()
        self._player = AudioPlayer()

        self._tray = QSystemTrayIcon()
        self._tray.setIcon(self._create_icon())
        self._tray.setToolTip("AudioPlay - No file loaded")
        self._tray.activated.connect(self._on_tray_activated)

        self._menu = QMenu()
        self._setup_menu()
        self._tray.setContextMenu(self._menu)

        self._player.playback_state_changed.connect(self._update_play_action)
        self._player.set_volume(self._settings.volume)

        if self._settings.last_file:
            if self._player.load(self._settings.last_file):
                self._update_tooltip()
                self._player.play()

    def _create_icon(self) -> QIcon:
        """Create or load the tray icon."""
        icon_path = Path(__file__).parent / "resources" / "icon.png"
        if icon_path.exists():
            return QIcon(str(icon_path))

        pixmap = QPixmap(64, 64)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setBrush(QColor(70, 130, 180))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(4, 4, 56, 56)

        painter.setPen(QColor(255, 255, 255))
        font = QFont("Arial", 24, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "A")

        painter.end()

        return QIcon(pixmap)

    def _setup_menu(self) -> None:
        """Set up the tray context menu."""
        self._play_action = QAction("Play", self._menu)
        self._play_action.triggered.connect(self._on_play_toggle)
        self._menu.addAction(self._play_action)

        volume_action = QWidgetAction(self._menu)
        self._volume_widget = VolumeWidget(self._player, self._settings)
        volume_action.setDefaultWidget(self._volume_widget)
        self._menu.addAction(volume_action)

        open_action = QAction("Open File...", self._menu)
        open_action.triggered.connect(self._on_open_file)
        self._menu.addAction(open_action)

        self._menu.addSeparator()

        self._startup_action = QAction("Start with System", self._menu)
        self._startup_action.setCheckable(True)
        self._startup_action.setChecked(startup.is_startup_enabled())
        self._startup_action.triggered.connect(self._on_startup_toggle)
        self._menu.addAction(self._startup_action)

        self._menu.addSeparator()

        exit_action = QAction("Exit", self._menu)
        exit_action.triggered.connect(self._on_exit)
        self._menu.addAction(exit_action)

    def _on_play_toggle(self) -> None:
        """Toggle play/pause."""
        self._player.toggle()

    def _update_play_action(self, is_playing: bool) -> None:
        """Update play action text based on state."""
        self._play_action.setText("Pause" if is_playing else "Play")
        self._update_tooltip()

    def _update_tooltip(self) -> None:
        """Update tray icon tooltip."""
        if self._player.current_file_name:
            state = "Playing" if self._player.is_playing else "Paused"
            self._tray.setToolTip(f"AudioPlay - {self._player.current_file_name} ({state})")
        else:
            self._tray.setToolTip("AudioPlay - No file loaded")

    def _on_open_file(self) -> None:
        """Open file picker dialog."""
        file_path, _ = QFileDialog.getOpenFileName(
            None,
            "Open Audio File",
            str(Path.home()),
            "Audio Files (*.mp3 *.wav *.ogg *.flac *.m4a *.aac);;All Files (*)"
        )

        if file_path:
            if self._player.load(file_path):
                self._settings.last_file = file_path
                self._player.play()
                self._update_tooltip()
            else:
                self._tray.showMessage(
                    "AudioPlay",
                    f"Could not load file: {file_path}",
                    QSystemTrayIcon.MessageIcon.Warning,
                    3000
                )

    def _on_startup_toggle(self, checked: bool) -> None:
        """Toggle startup with system."""
        success = startup.set_startup_enabled(checked)
        if success:
            self._settings.auto_start = checked
        else:
            self._startup_action.setChecked(not checked)
            self._tray.showMessage(
                "AudioPlay",
                "Failed to update startup settings",
                QSystemTrayIcon.MessageIcon.Warning,
                3000
            )

    def _on_tray_activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        """Handle tray icon activation (double-click to toggle)."""
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self._player.toggle()

    def _on_exit(self) -> None:
        """Exit the application."""
        self._player.stop()
        QApplication.quit()

    def show(self) -> None:
        """Show the tray icon."""
        self._tray.show()
