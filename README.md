# AudioPlay

A lightweight, cross-platform system tray application that loops audio files in the background.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PySide6](https://img.shields.io/badge/GUI-PySide6-green.svg)](https://doc.qt.io/qtforpython/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Features

- **System Tray Integration** - Runs minimized in your system tray
- **Audio Looping** - Seamlessly loops any audio file (MP3, WAV, OGG, FLAC, M4A, AAC)
- **Volume Control** - Adjust volume directly from the tray menu
- **Persistent Settings** - Remembers your last file and volume between sessions
- **Auto-Start** - Option to launch automatically when your system starts
- **Cross-Platform** - Works on Windows, macOS, and Linux

## Extras
- `resources/keep_awake_19kHz.wav` - A 19 kHz tone used to silently keep bluetooth speakers awake.

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install PySide6 directly:

```bash
pip install PySide6
```

## Usage

### Running the Application

**Windows (PowerShell/CMD):**
```powershell
python main.py
```

**macOS/Linux:**
```bash
python3 main.py
```

### Tray Menu Options

| Option | Description |
|--------|-------------|
| **Play/Pause** | Toggle audio playback |
| **Volume** | Slider to adjust volume (0-100%) |
| **Open File...** | Select an audio file to play |
| **Start with System** | Enable/disable auto-start on login |
| **Exit** | Close the application |

### Keyboard Shortcuts

- **Double-click tray icon** - Toggle play/pause

## Configuration

Settings are stored in a platform-specific location:

| Platform | Location |
|----------|----------|
| Windows | `%APPDATA%\AudioPlay\settings.json` |
| macOS | `~/Library/Application Support/AudioPlay/settings.json` |
| Linux | `~/.config/AudioPlay/settings.json` |

## Project Structure

```
AudioPlay/
├── main.py           # Application entry point
├── tray_app.py       # System tray and menu implementation
├── audio_player.py   # Audio playback with looping
├── settings.py       # Settings persistence
├── startup.py        # OS startup registration
├── resources/
│   └── icon.png      # Tray icon
└── requirements.txt  # Dependencies
```

## Supported Audio Formats

- MP3
- WAV
- OGG
- FLAC
- M4A
- AAC

*Format support depends on your system's Qt multimedia backends.*

## Building Standalone Executable (Optional)

To create a standalone executable that doesn't require Python:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=resources/icon.png --name=AudioPlay main.py
```

The executable will be in the `dist/` folder.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Support

- **Website:** [chameleonlabs.ai](https://chameleonlabs.ai)
- **Discord:** [Join our community](https://discord.gg/chameleonlabs)
- **Issues:** [GitHub Issues](../../issues)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [PySide6](https://doc.qt.io/qtforpython/) (Qt for Python)
- Icon designed for AudioPlay

---

Made with care by [Chameleon Labs](https://chameleonlabs.ai)
