"""Audio playback with looping support."""

from pathlib import Path
from PySide6.QtCore import QUrl, Signal, QObject
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput


class AudioPlayer(QObject):
    """Wrapper around QMediaPlayer with looping support."""

    playback_state_changed = Signal(bool)  # True if playing

    def __init__(self, parent=None):
        super().__init__(parent)
        self._audio_output = QAudioOutput()
        self._player = QMediaPlayer()
        self._player.setAudioOutput(self._audio_output)

        self._player.mediaStatusChanged.connect(self._on_status_changed)
        self._player.playbackStateChanged.connect(self._on_playback_state_changed)

        self._current_file: str = ""

    def _on_status_changed(self, status: QMediaPlayer.MediaStatus) -> None:
        """Restart playback when media ends (loop)."""
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self._player.setPosition(0)
            self._player.play()

    def _on_playback_state_changed(self, state: QMediaPlayer.PlaybackState) -> None:
        """Emit signal when playback state changes."""
        is_playing = state == QMediaPlayer.PlaybackState.PlayingState
        self.playback_state_changed.emit(is_playing)

    def load(self, file_path: str) -> bool:
        """Load an audio file. Returns True if file exists."""
        path = Path(file_path)
        if not path.exists():
            return False

        self._current_file = str(path)
        self._player.setSource(QUrl.fromLocalFile(str(path)))
        return True

    def play(self) -> None:
        """Start playback."""
        if self._player.source().isValid():
            self._player.play()

    def pause(self) -> None:
        """Pause playback."""
        self._player.pause()

    def stop(self) -> None:
        """Stop playback."""
        self._player.stop()

    def toggle(self) -> None:
        """Toggle between play and pause."""
        if self.is_playing:
            self.pause()
        else:
            self.play()

    @property
    def is_playing(self) -> bool:
        """Check if audio is currently playing."""
        return self._player.playbackState() == QMediaPlayer.PlaybackState.PlayingState

    @property
    def current_file(self) -> str:
        """Get the current file path."""
        return self._current_file

    @property
    def current_file_name(self) -> str:
        """Get just the filename of the current file."""
        if self._current_file:
            return Path(self._current_file).name
        return ""

    def set_volume(self, volume: int) -> None:
        """Set volume (0-100)."""
        self._audio_output.setVolume(volume / 100.0)

    def get_volume(self) -> int:
        """Get current volume (0-100)."""
        return int(self._audio_output.volume() * 100)
