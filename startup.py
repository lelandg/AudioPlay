"""Cross-platform startup registration for AudioPlay."""

import os
import sys
from pathlib import Path


def get_script_path() -> str:
    """Get the path to main.py."""
    return str(Path(__file__).parent / "main.py")


def _get_windows_startup_folder() -> Path:
    """Get Windows Startup folder path."""
    import winreg
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders"
        )
        startup_path, _ = winreg.QueryValueEx(key, "Startup")
        winreg.CloseKey(key)
        return Path(startup_path)
    except Exception:
        return Path(os.environ.get("APPDATA", "")) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"


def _get_vbs_content() -> str:
    """Generate VBS launcher content for Windows."""
    script_path = get_script_path()
    return f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "pythonw ""{script_path}""", 0, False
'''


def is_startup_enabled() -> bool:
    """Check if app is set to start with system."""
    if sys.platform == "win32":
        startup_folder = _get_windows_startup_folder()
        vbs_path = startup_folder / "AudioPlay.vbs"
        return vbs_path.exists()

    elif sys.platform == "darwin":
        plist_path = Path.home() / "Library" / "LaunchAgents" / "com.audioplay.app.plist"
        return plist_path.exists()

    else:  # Linux
        autostart_path = Path.home() / ".config" / "autostart" / "audioplay.desktop"
        return autostart_path.exists()


def enable_startup() -> bool:
    """Enable starting with system. Returns True on success."""
    try:
        if sys.platform == "win32":
            startup_folder = _get_windows_startup_folder()
            startup_folder.mkdir(parents=True, exist_ok=True)
            vbs_path = startup_folder / "AudioPlay.vbs"
            with open(vbs_path, "w", encoding="utf-8") as f:
                f.write(_get_vbs_content())
            return True

        elif sys.platform == "darwin":
            plist_dir = Path.home() / "Library" / "LaunchAgents"
            plist_dir.mkdir(parents=True, exist_ok=True)
            plist_path = plist_dir / "com.audioplay.app.plist"

            script_path = get_script_path()
            python_path = sys.executable

            plist_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.audioplay.app</string>
    <key>ProgramArguments</key>
    <array>
        <string>{python_path}</string>
        <string>{script_path}</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <false/>
</dict>
</plist>
'''
            with open(plist_path, "w", encoding="utf-8") as f:
                f.write(plist_content)
            return True

        else:  # Linux
            autostart_dir = Path.home() / ".config" / "autostart"
            autostart_dir.mkdir(parents=True, exist_ok=True)
            desktop_path = autostart_dir / "audioplay.desktop"

            script_path = get_script_path()
            python_path = sys.executable

            desktop_content = f'''[Desktop Entry]
Type=Application
Name=AudioPlay
Comment=System tray audio looper
Exec={python_path} {script_path}
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;
StartupNotify=false
'''
            with open(desktop_path, "w", encoding="utf-8") as f:
                f.write(desktop_content)
            return True

    except Exception:
        return False


def disable_startup() -> bool:
    """Disable starting with system. Returns True on success."""
    try:
        if sys.platform == "win32":
            startup_folder = _get_windows_startup_folder()
            vbs_path = startup_folder / "AudioPlay.vbs"
            if vbs_path.exists():
                vbs_path.unlink()
            return True

        elif sys.platform == "darwin":
            plist_path = Path.home() / "Library" / "LaunchAgents" / "com.audioplay.app.plist"
            if plist_path.exists():
                plist_path.unlink()
            return True

        else:  # Linux
            desktop_path = Path.home() / ".config" / "autostart" / "audioplay.desktop"
            if desktop_path.exists():
                desktop_path.unlink()
            return True

    except Exception:
        return False


def set_startup_enabled(enabled: bool) -> bool:
    """Set startup state. Returns True on success."""
    if enabled:
        return enable_startup()
    else:
        return disable_startup()
