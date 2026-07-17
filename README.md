# Desktop Wallpaper Changer

> Automatically download high-quality wallpapers from Unsplash and set them as your desktop background.

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/PerryLink/desktop-wallpaper-changer)

---

## Features

- Fetches random high-quality wallpapers from the Unsplash API
- Falls back to Lorem Picsum when the Unsplash source endpoint is unavailable
- Cross-platform support: Windows 10/11, macOS 10.14+, Linux (GNOME)
- Scheduled auto-refresh via system task scheduler
- Customizable search keywords and image resolution
- Automatic cleanup of local cache

## Quick Start

**Install**

```bash
pip install wallpaper-changer
```

**Change wallpaper immediately**

```bash
wallpaper change
```

## Usage

### Change Wallpaper

```bash
wallpaper change
```

### Schedule Auto-Refresh

```bash
# Refresh every hour
wallpaper install-scheduler --interval 1h

# Refresh every day
wallpaper install-scheduler --interval 1d
```

### Remove Scheduler

```bash
wallpaper uninstall-scheduler
```

## Configuration

The config file is located at `~/.wallpaper-changer/config.json`:

```json
{
  "unsplash_api_key": "",
  "resolution": "1920x1080",
  "query": "nature",
  "cache_size": 10
}
```

| Field | Description | Default |
|-------|-------------|---------|
| `unsplash_api_key` | Your Unsplash API key | `""` |
| `resolution` | Image resolution | `1920x1080` |
| `query` | Search keyword (e.g. nature, city, mountains) | `nature` |
| `cache_size` | Number of cached images to keep locally | `10` |

Cached images are stored in `~/.wallpaper-changer/cache/`.

## Project Structure

```
desktop-wallpaper-changer/
├── src/
│   └── wallpaper_changer/
│       ├── cli.py          # CLI entry point (Click)
│       ├── core.py         # Core orchestration logic
│       ├── wallpaper.py    # Platform-specific wallpaper setters
│       ├── scheduler.py    # System task scheduler integration
│       └── config.py       # Configuration management
├── tests/                  # Test suite
├── pyproject.toml          # Project metadata and dependencies
└── README.md
```

## Platform Support

| Platform | Status | Implementation |
|----------|--------|----------------|
| Windows 10/11 | ✅ | `ctypes.windll.user32.SystemParametersInfoW` |
| macOS 10.14+ | ✅ | `osascript` AppleScript |
| Linux (GNOME) | ✅ | `gsettings` |

## Tech Stack

- **Python 3.8+**
- [Click](https://click.palletsprojects.com/) — CLI framework
- [Requests](https://requests.readthedocs.io/) — HTTP client for Unsplash API
- [Poetry](https://python-poetry.org/) — dependency management and packaging

## License

Copyright 2026 PerryLink (novelnexusai@outlook.com)

Licensed under the [Apache License 2.0](LICENSE).

---

# 桌面壁纸更换器

> 自动从 Unsplash 下载高质量壁纸并设置为桌面背景。

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/PerryLink/desktop-wallpaper-changer)

---

## 核心特性

- 从 Unsplash API 获取随机高质量壁纸
- Unsplash source 接口不可用时自动回退到 Lorem Picsum
- 跨平台支持：Windows 10/11、macOS 10.14+、Linux（GNOME）
- 通过系统定时任务自动定期更换壁纸
- 可自定义搜索关键词和图片分辨率
- 自动清理本地缓存

## 快速开始

**安装**

```bash
pip install wallpaper-changer
```

**立即更换壁纸**

```bash
wallpaper change
```

## 使用指南

### 更换壁纸

```bash
wallpaper change
```

### 配置定时任务（自动更换）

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

## 配置说明

配置文件位于 `~/.wallpaper-changer/config.json`，可手动编辑：

```json
{
  "unsplash_api_key": "",
  "resolution": "1920x1080",
  "query": "nature",
  "cache_size": 10
}
```

| 字段 | 说明 | 默认值 |
|------|------|--------|
| `unsplash_api_key` | 你的 Unsplash API 密钥 | `""` |
| `resolution` | 图片分辨率 | `1920x1080` |
| `query` | 搜索关键词（如 nature、city、mountains） | `nature` |
| `cache_size` | 本地缓存保留数量 | `10` |

缓存图片保存在 `~/.wallpaper-changer/cache/`。

## 项目结构

```
desktop-wallpaper-changer/
├── src/
│   └── wallpaper_changer/
│       ├── cli.py          # CLI 入口（Click）
│       ├── core.py         # 核心调度逻辑
│       ├── wallpaper.py    # 各平台壁纸设置实现
│       ├── scheduler.py    # 系统定时任务集成
│       └── config.py       # 配置管理
├── tests/                  # 测试套件
├── pyproject.toml          # 项目元信息与依赖
└── README.md
```

## 平台支持

| 平台 | 状态 | 实现方式 |
|------|------|----------|
| Windows 10/11 | ✅ | `ctypes.windll.user32.SystemParametersInfoW` |
| macOS 10.14+ | ✅ | `osascript` AppleScript |
| Linux (GNOME) | ✅ | `gsettings` |

## 技术栈

- **Python 3.8+**
- [Click](https://click.palletsprojects.com/) — CLI 框架
- [Requests](https://requests.readthedocs.io/) — Unsplash API HTTP 客户端
- [Poetry](https://python-poetry.org/) — 依赖管理与打包

## 许可证

Copyright 2026 PerryLink (novelnexusai@outlook.com)

本项目采用 [Apache License 2.0](LICENSE) 开源。
