import platform
import subprocess
import sys
from pathlib import Path


INTERVAL_MAP_WINDOWS = {"1h": "HOURLY", "1d": "DAILY"}
INTERVAL_SECONDS = {"1h": 3600, "1d": 86400}


def install_scheduler(interval: str = "1h") -> None:
    """安装系统定时任务"""
    if interval not in INTERVAL_SECONDS:
        raise ValueError(f"不支持的间隔: {interval} (可选: 1h, 1d)")

    system = platform.system()

    if system == "Windows":
        _install_windows_task(interval)
    elif system == "Darwin":
        _install_macos_launchd(interval)
    else:
        raise OSError(
            f"暂不支持 {system} 平台的自动配置，请手动配置 cron:\n"
            f"  crontab -e\n"
            f"  # 每小时: 0 * * * * wallpaper change\n"
            f"  # 每天:   0 9 * * * wallpaper change"
        )


def uninstall_scheduler() -> None:
    """移除系统定时任务"""
    system = platform.system()

    if system == "Windows":
        subprocess.run(
            ["schtasks", "/delete", "/tn", "WallpaperChanger", "/f"],
            check=True,
        )
    elif system == "Darwin":
        plist_path = Path.home() / "Library/LaunchAgents/com.wallpaper-changer.plist"
        if plist_path.exists():
            subprocess.run(["launchctl", "unload", str(plist_path)], check=True)
            plist_path.unlink()
        else:
            raise FileNotFoundError("未找到定时任务配置文件")
    else:
        raise OSError(f"暂不支持 {system} 平台的自动卸载，请手动编辑 crontab")


def _install_windows_task(interval: str) -> None:
    """创建 Windows 计划任务"""
    schedule = INTERVAL_MAP_WINDOWS.get(interval, "HOURLY")

    cmd = [
        "schtasks",
        "/create",
        "/tn",
        "WallpaperChanger",
        "/tr",
        f'"{sys.executable}" -m wallpaper_changer change',
        "/sc",
        schedule,
        "/f",
    ]
    subprocess.run(cmd, check=True)


def _install_macos_launchd(interval: str) -> None:
    """创建 macOS launchd plist"""
    plist_dir = Path.home() / "Library/LaunchAgents"
    plist_path = plist_dir / "com.wallpaper-changer.plist"
    interval_seconds = INTERVAL_SECONDS.get(interval, 3600)

    plist_content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"'
        ' "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
        '<plist version="1.0">\n'
        "<dict>\n"
        "    <key>Label</key>\n"
        "    <string>com.wallpaper-changer</string>\n"
        "    <key>ProgramArguments</key>\n"
        "    <array>\n"
        f"        <string>{sys.executable}</string>\n"
        "        <string>-m</string>\n"
        "        <string>wallpaper_changer</string>\n"
        "        <string>change</string>\n"
        "    </array>\n"
        "    <key>StartInterval</key>\n"
        f"    <integer>{interval_seconds}</integer>\n"
        "    <key>RunAtLoad</key>\n"
        "    <true/>\n"
        "</dict>\n"
        "</plist>"
    )

    plist_dir.mkdir(parents=True, exist_ok=True)
    plist_path.write_text(plist_content)
    subprocess.run(["launchctl", "load", str(plist_path)], check=True)
