# Desktop Wallpaper Changer 实现计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**目标:** 构建一个跨平台的 CLI 工具,从 Unsplash API 下载壁纸并自动设置为桌面背景

**架构:** 纯 CLI 工具 + 系统定时任务。核心模块包括 API 调用、图片下载、平台适配层(Windows/macOS/Linux)、定时任务配置助手。使用 Click 构建 CLI,requests 处理 HTTP,ctypes/subprocess 调用系统 API。

**技术栈:** Python 3.8+, Click, Requests, ctypes (Windows), subprocess (macOS/Linux)

---

## Task 1: 项目初始化

**文件:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `README.md`
- Create: `src/wallpaper_changer/__init__.py`

**Step 1: 创建 pyproject.toml**

```toml
[tool.poetry]
name = "wallpaper-changer"
version = "0.1.0"
description = "自动从 Unsplash 下载并设置桌面壁纸"
authors = ["Your Name <you@example.com>"]
readme = "README.md"
packages = [{include = "wallpaper_changer", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
requests = "^2.31.0"
click = "^8.1.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
pytest-mock = "^3.12.0"
black = "^23.0.0"

[tool.poetry.scripts]
wallpaper = "wallpaper_changer.cli:cli"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

**Step 2: 创建 .gitignore**

```
__pycache__/
*.py[cod]
*$py.class
.pytest_cache/
dist/
build/
*.egg-info/
.venv/
venv/
```

**Step 3: 创建基础 README.md**

```markdown
# Desktop Wallpaper Changer

自动从 Unsplash 下载高质量壁纸并设置为桌面背景。

## 安装

```bash
pip install wallpaper-changer
```

## 使用

```bash
wallpaper change              # 立即更换壁纸
wallpaper install-scheduler   # 配置定时任务
```
```

**Step 4: 创建包初始化文件**

```python
"""Desktop Wallpaper Changer - 自动壁纸更换工具"""

__version__ = "0.1.0"
```

**Step 5: 安装依赖**

运行: `cd /d/100project/89-desktop-wallpaper-changer && poetry install`
预期: 成功安装所有依赖

**Step 6: 提交**

```bash
git add pyproject.toml .gitignore README.md src/wallpaper_changer/__init__.py
git commit -m "chore: initialize project structure"
```

---

## Task 2: 配置管理模块

**文件:**
- Create: `src/wallpaper_changer/config.py`
- Create: `tests/test_config.py`

**Step 1: 编写配置管理测试**

```python
import json
from pathlib import Path
import pytest
from wallpaper_changer.config import Config

def test_config_creates_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    config = Config()
    assert config.config_dir.exists()
    assert config.cache_dir.exists()

def test_config_loads_defaults():
    config = Config()
    assert config.resolution == "1920x1080"
    assert config.query == "nature"
    assert config.cache_size == 10
```

**Step 2: 运行测试验证失败**

运行: `pytest tests/test_config.py -v`
预期: FAIL - "No module named 'wallpaper_changer.config'"

**Step 3: 实现配置管理**

```python
import json
from pathlib import Path
from typing import Optional

class Config:
    def __init__(self):
        self.config_dir = Path.home() / ".wallpaper-changer"
        self.cache_dir = self.config_dir / "cache"
        self.config_file = self.config_dir / "config.json"

        self.config_dir.mkdir(exist_ok=True)
        self.cache_dir.mkdir(exist_ok=True)

        self._load_config()

    def _load_config(self):
        if self.config_file.exists():
            with open(self.config_file) as f:
                data = json.load(f)
        else:
            data = {}

        self.unsplash_api_key = data.get("unsplash_api_key", "")
        self.resolution = data.get("resolution", "1920x1080")
        self.query = data.get("query", "nature")
        self.cache_size = data.get("cache_size", 10)

    def save(self):
        data = {
            "unsplash_api_key": self.unsplash_api_key,
            "resolution": self.resolution,
            "query": self.query,
            "cache_size": self.cache_size
        }
        with open(self.config_file, "w") as f:
            json.dump(data, f, indent=2)
```

**Step 4: 运行测试验证通过**

运行: `pytest tests/test_config.py -v`
预期: PASS

**Step 5: 提交**

```bash
git add src/wallpaper_changer/config.py tests/test_config.py
git commit -m "feat: add configuration management"
```

---

## Task 3: 核心下载逻辑

**文件:**
- Create: `src/wallpaper_changer/core.py`
- Create: `tests/test_core.py`

**Step 1: 编写下载测试**

```python
import pytest
from unittest.mock import Mock, patch
from wallpaper_changer.core import fetch_random_image, download_image

def test_fetch_random_image_success():
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "urls": {"raw": "https://example.com/image.jpg"}
        }
        url = fetch_random_image("nature")
        assert url == "https://example.com/image.jpg"

def test_download_image_success(tmp_path):
    with patch("requests.get") as mock_get:
        mock_get.return_value.content = b"fake_image_data"
        save_path = tmp_path / "test.jpg"
        download_image("https://example.com/image.jpg", save_path)
        assert save_path.exists()
        assert save_path.read_bytes() == b"fake_image_data"
```

**Step 2: 运行测试验证失败**

运行: `pytest tests/test_core.py -v`
预期: FAIL - "No module named 'wallpaper_changer.core'"

**Step 3: 实现核心下载逻辑**

```python
import requests
from pathlib import Path
from typing import Optional

def fetch_random_image(query: str = "nature", resolution: str = "1920x1080") -> str:
    """从 Unsplash API 获取随机图片 URL"""
    url = "https://source.unsplash.com/random/{}/?{}".format(resolution, query)
    response = requests.get(url, allow_redirects=True)
    response.raise_for_status()
    return response.url

def download_image(url: str, save_path: Path) -> None:
    """下载图片到本地"""
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    save_path.write_bytes(response.content)

def cleanup_cache(cache_dir: Path, keep: int = 10) -> None:
    """清理旧缓存,保留最近的图片"""
    images = sorted(cache_dir.glob("*.jpg"), key=lambda p: p.stat().st_mtime, reverse=True)
    for img in images[keep:]:
        img.unlink()
```

**Step 4: 运行测试验证通过**

运行: `pytest tests/test_core.py -v`
预期: PASS

**Step 5: 提交**

```bash
git add src/wallpaper_changer/core.py tests/test_core.py
git commit -m "feat: add image download logic"
```

---

## Task 4: 平台适配层 - Windows

**文件:**
- Create: `src/wallpaper_changer/wallpaper.py`
- Create: `tests/test_wallpaper.py`

**Step 1: 编写 Windows 壁纸设置测试**

```python
import pytest
from unittest.mock import Mock, patch
from pathlib import Path
from wallpaper_changer.wallpaper import set_wallpaper

@patch("platform.system", return_value="Windows")
@patch("ctypes.windll")
def test_set_wallpaper_windows(mock_windll, mock_platform, tmp_path):
    image_path = tmp_path / "test.jpg"
    image_path.write_text("fake")
    set_wallpaper(str(image_path))
    mock_windll.user32.SystemParametersInfoW.assert_called_once()
```

**Step 2: 运行测试验证失败**

运行: `pytest tests/test_wallpaper.py -v`
预期: FAIL - "No module named 'wallpaper_changer.wallpaper'"

**Step 3: 实现 Windows 平台适配**

```python
import platform
import ctypes
import subprocess
from pathlib import Path

def set_wallpaper(image_path: str) -> None:
    """设置桌面壁纸 - 跨平台"""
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
    SPI_SETDESKWALLPAPER = 20
    abs_path = str(Path(image_path).absolute())
    ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, abs_path, 3)

def _set_wallpaper_macos(image_path: str) -> None:
    """macOS 平台设置壁纸"""
    script = f'''
    tell application "System Events"
        tell every desktop
            set picture to "{image_path}"
        end tell
    end tell
    '''
    subprocess.run(["osascript", "-e", script], check=True)

def _set_wallpaper_linux(image_path: str) -> None:
    """Linux 平台设置壁纸"""
    try:
        subprocess.run(["gsettings", "set", "org.gnome.desktop.background",
                       "picture-uri", f"file://{image_path}"], check=True)
    except FileNotFoundError:
        raise OSError("未找到 gsettings,请安装 GNOME 或使用其他桌面环境")
```

**Step 4: 运行测试验证通过**

运行: `pytest tests/test_wallpaper.py -v`
预期: PASS

**Step 5: 提交**

```bash
git add src/wallpaper_changer/wallpaper.py tests/test_wallpaper.py
git commit -m "feat: add cross-platform wallpaper setter"
```

---

## Task 5: CLI 命令 - change

**文件:**
- Create: `src/wallpaper_changer/cli.py`
- Modify: `src/wallpaper_changer/__main__.py`

**Step 1: 创建 CLI 入口**

```python
import click
from pathlib import Path
from datetime import datetime
from .config import Config
from .core import fetch_random_image, download_image, cleanup_cache
from .wallpaper import set_wallpaper

@click.group()
def cli():
    """Desktop Wallpaper Changer - 自动壁纸更换工具"""
    pass

@cli.command()
def change():
    """立即更换壁纸"""
    try:
        config = Config()

        click.echo("正在获取随机壁纸...")
        url = fetch_random_image(config.query, config.resolution)

        click.echo("正在下载图片...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = config.cache_dir / f"wallpaper_{timestamp}.jpg"
        download_image(url, save_path)

        click.echo("正在设置壁纸...")
        set_wallpaper(str(save_path))

        click.echo("正在清理缓存...")
        cleanup_cache(config.cache_dir, config.cache_size)

        click.echo(click.style("✓ 壁纸更换成功!", fg="green"))
    except Exception as e:
        click.echo(click.style(f"✗ 错误: {e}", fg="red"), err=True)
        raise click.Abort()

if __name__ == "__main__":
    cli()
```

**Step 2: 创建 __main__.py**

```python
from .cli import cli

if __name__ == "__main__":
    cli()
```

**Step 3: 手动测试**

运行: `poetry run wallpaper change`
预期: 成功下载并设置壁纸

**Step 4: 提交**

```bash
git add src/wallpaper_changer/cli.py src/wallpaper_changer/__main__.py
git commit -m "feat: add change command"
```

---

## Task 6: 定时任务配置助手

**文件:**
- Create: `src/wallpaper_changer/scheduler.py`
- Modify: `src/wallpaper_changer/cli.py`

**Step 1: 实现 Windows 定时任务**

```python
import platform
import subprocess
import sys
from pathlib import Path

def install_scheduler(interval: str = "1h") -> None:
    """安装系统定时任务"""
    system = platform.system()

    if system == "Windows":
        _install_windows_task(interval)
    elif system == "Darwin":
        _install_macos_launchd(interval)
    else:
        raise OSError(f"暂不支持 {system} 平台的自动配置,请手动配置 cron")

def _install_windows_task(interval: str) -> None:
    """创建 Windows 计划任务"""
    python_exe = sys.executable
    script_path = Path(python_exe).parent / "Scripts" / "wallpaper.exe"

    interval_map = {"1h": "HOURLY", "1d": "DAILY"}
    schedule = interval_map.get(interval, "HOURLY")

    cmd = [
        "schtasks", "/create",
        "/tn", "WallpaperChanger",
        "/tr", f'"{script_path}" change',
        "/sc", schedule,
        "/f"
    ]
    subprocess.run(cmd, check=True)

def _install_macos_launchd(interval: str) -> None:
    """创建 macOS launchd plist"""
    python_exe = sys.executable
    plist_path = Path.home() / "Library/LaunchAgents/com.wallpaper-changer.plist"

    interval_seconds = {"1h": 3600, "1d": 86400}.get(interval, 3600)

    plist_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.wallpaper-changer</string>
    <key>ProgramArguments</key>
    <array>
        <string>{python_exe}</string>
        <string>-m</string>
        <string>wallpaper_changer</string>
        <string>change</string>
    </array>
    <key>StartInterval</key>
    <integer>{interval_seconds}</integer>
    <key>RunAtLoad</key>
    <true/>
</dict>
</plist>'''

    plist_path.parent.mkdir(exist_ok=True)
    plist_path.write_text(plist_content)
    subprocess.run(["launchctl", "load", str(plist_path)], check=True)

def uninstall_scheduler() -> None:
    """移除系统定时任务"""
    system = platform.system()

    if system == "Windows":
        subprocess.run(["schtasks", "/delete", "/tn", "WallpaperChanger", "/f"], check=True)
    elif system == "Darwin":
        plist_path = Path.home() / "Library/LaunchAgents/com.wallpaper-changer.plist"
        subprocess.run(["launchctl", "unload", str(plist_path)], check=True)
        plist_path.unlink()
```

**Step 2: 添加 CLI 命令**

在 `cli.py` 中添加:

```python
from .scheduler import install_scheduler, uninstall_scheduler

@cli.command()
@click.option("--interval", default="1h", help="更换间隔 (1h, 1d)")
def install_scheduler_cmd(interval):
    """配置系统定时任务"""
    try:
        install_scheduler(interval)
        click.echo(click.style(f"✓ 定时任务已配置 (间隔: {interval})", fg="green"))
    except Exception as e:
        click.echo(click.style(f"✗ 错误: {e}", fg="red"), err=True)
        raise click.Abort()

@cli.command()
def uninstall_scheduler_cmd():
    """移除系统定时任务"""
    try:
        uninstall_scheduler()
        click.echo(click.style("✓ 定时任务已移除", fg="green"))
    except Exception as e:
        click.echo(click.style(f"✗ 错误: {e}", fg="red"), err=True)
        raise click.Abort()
```

**Step 3: 手动测试**

运行: `poetry run wallpaper install-scheduler --interval 1h`
预期: 成功配置定时任务

**Step 4: 提交**

```bash
git add src/wallpaper_changer/scheduler.py src/wallpaper_changer/cli.py
git commit -m "feat: add scheduler installation commands"
```

---

## Task 7: 完善 README 和文档

**文件:**
- Modify: `README.md`
- Create: `LICENSE`

**Step 1: 更新 README**

```markdown
# Desktop Wallpaper Changer 🖼️

自动从 Unsplash 下载高质量壁纸并设置为桌面背景。

## 特性

- 🎨 从 Unsplash 获取高质量随机壁纸
- 🖥️ 跨平台支持 (Windows/macOS/Linux)
- ⏰ 支持系统定时任务自动更换
- 🎯 可自定义搜索关键词和分辨率
- 🧹 自动清理旧缓存

## 安装

```bash
pip install wallpaper-changer
```

## 使用

### 立即更换壁纸

```bash
wallpaper change
```

### 配置定时任务

```bash
# 每小时更换一次
wallpaper install-scheduler --interval 1h

# 每天更换一次
wallpaper install-scheduler --interval 1d
```

### 移除定时任务

```bash
wallpaper uninstall-scheduler
```

## 配置

配置文件位于 `~/.wallpaper-changer/config.json`:

```json
{
  "resolution": "1920x1080",
  "query": "nature",
  "cache_size": 10
}
```

## 支持的平台

- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (GNOME)

## 许可证

MIT License
```

**Step 2: 创建 LICENSE**

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Step 3: 提交**

```bash
git add README.md LICENSE
git commit -m "docs: update README and add LICENSE"
```

---

## Task 8: 最终测试和验证

**Step 1: 运行所有测试**

运行: `pytest tests/ -v`
预期: 所有测试通过

**Step 2: 手动功能测试**

```bash
# 测试更换壁纸
poetry run wallpaper change

# 测试配置定时任务
poetry run wallpaper install-scheduler --interval 1h

# 验证定时任务已创建
# Windows: schtasks /query /tn WallpaperChanger
# macOS: launchctl list | grep wallpaper
```

**Step 3: 代码格式化**

运行: `poetry run black src/ tests/`
预期: 代码格式化完成

**Step 4: 最终提交**

```bash
git add -A
git commit -m "chore: format code and final cleanup"
```

---

## 完成检查清单

- [ ] 所有测试通过
- [ ] 手动测试所有命令
- [ ] README 文档完整
- [ ] 代码格式化
- [ ] 所有功能已提交

## 后续优化 (可选)

1. 添加更多图片源支持
2. 支持多显示器
3. 添加图形界面
4. 支持壁纸历史记录
