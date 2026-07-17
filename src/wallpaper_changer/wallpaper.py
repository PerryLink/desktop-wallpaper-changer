import platform
import subprocess
from pathlib import Path


def set_wallpaper(image_path: str) -> None:
    """设置桌面壁纸 - 跨平台统一接口"""
    system = platform.system()

    if system == "Windows":
        _set_wallpaper_windows(image_path)
    elif system == "Darwin":
        _set_wallpaper_macos(image_path)
    elif system == "Linux":
        _set_wallpaper_linux(image_path)
    else:
        raise OSError(f"不支持的操作系统: {system}")


def _set_wallpaper_windows(image_path: str) -> None:
    """Windows 平台设置壁纸"""
    import ctypes

    SPI_SETDESKWALLPAPER = 20
    abs_path = str(Path(image_path).absolute())
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, abs_path, 3)


def _set_wallpaper_macos(image_path: str) -> None:
    """macOS 平台设置壁纸"""
    abs_path = str(Path(image_path).absolute())
    script = (
        'tell application "System Events"\n'
        "    tell every desktop\n"
        f'        set picture to "{abs_path}"\n'
        "    end tell\n"
        "end tell"
    )
    subprocess.run(["osascript", "-e", script], check=True)


def _set_wallpaper_linux(image_path: str) -> None:
    """Linux 平台设置壁纸 (GNOME)"""
    abs_path = str(Path(image_path).absolute())
    try:
        subprocess.run(
            [
                "gsettings",
                "set",
                "org.gnome.desktop.background",
                "picture-uri",
                f"file://{abs_path}",
            ],
            check=True,
        )
    except FileNotFoundError:
        raise OSError("未找到 gsettings，请安装 GNOME 桌面环境或手动设置壁纸")
