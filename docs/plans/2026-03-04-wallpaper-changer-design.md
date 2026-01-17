# Desktop Wallpaper Changer - 设计文档

**日期:** 2026-03-04
**状态:** 已批准
**方案:** 方案 A - 纯 CLI + 系统定时任务

---

## 1. 项目概述

**项目名称:** `desktop-wallpaper-changer`
**核心功能:** 自动从 Unsplash API 下载高质量壁纸并设置为桌面背景
**目标用户:** Python 开发者、CLI 工具用户、技术极客
**核心痛点:** 解决懒得找壁纸、桌面万年不变的枯燥

**MVP 目标:** 24 小时内完成可用版本

---

## 2. 架构设计

### 核心架构

```
用户命令 → CLI 入口 → 核心逻辑 → 平台适配层 → 系统 API
                ↓
         Unsplash API → 图片下载 → 本地缓存
```

### 模块划分

- `cli.py` - 命令行接口,使用 `click` 框架
- `core.py` - 核心业务逻辑(下载图片、设置壁纸)
- `wallpaper.py` - 平台适配层(Windows/macOS/Linux)
- `scheduler.py` - 定时任务配置助手
- `config.py` - 配置管理(API key、缓存路径等)

### 数据流

1. 用户执行命令 → CLI 解析参数
2. 调用 Unsplash API 获取随机图片 URL
3. 下载图片到本地缓存目录(`~/.wallpaper-changer/cache/`)
4. 根据操作系统调用对应的系统 API 设置壁纸
5. 清理旧缓存(保留最近 10 张)

---

## 3. 核心组件设计

### CLI 命令结构

```bash
wallpaper change              # 立即更换壁纸
wallpaper install-scheduler   # 配置系统定时任务
wallpaper uninstall-scheduler # 移除定时任务
wallpaper config              # 配置 API key 等
```

### 核心模块

#### wallpaper.py - 平台适配层

- `set_wallpaper(image_path: str)` - 统一接口
- Windows: 使用 `ctypes` 调用 `SystemParametersInfoW`
- macOS: 使用 `subprocess` 调用 `osascript`
- Linux: 尝试多种方法(gsettings/feh/nitrogen)

#### core.py - 核心逻辑

- `fetch_random_image()` - 从 Unsplash API 获取随机图片
- `download_image(url, save_path)` - 下载图片到本地
- `change_wallpaper()` - 完整流程:获取→下载→设置
- `cleanup_cache(keep=10)` - 清理旧缓存

#### scheduler.py - 定时任务助手

- `install_windows_task(interval)` - 创建 Windows 计划任务
- `install_macos_launchd(interval)` - 创建 macOS launchd plist
- `uninstall_scheduler()` - 移除定时任务

#### config.py - 配置管理

- 配置文件位置: `~/.wallpaper-changer/config.json`
- 缓存目录: `~/.wallpaper-changer/cache/`
- 支持配置: API key(可选)、图片分辨率、主题(nature/city等)

---

## 4. 错误处理与边界情况

### 错误处理策略

- **网络错误:** API 调用失败时重试 3 次,失败后提示用户检查网络
- **权限错误:** 设置壁纸失败时提示用户检查系统权限
- **配置错误:** API key 无效时提示用户重新配置
- **平台不支持:** Linux 上如果所有方法都失败,提示用户手动安装工具

### 边界情况

- **首次运行:** 自动创建配置目录和缓存目录
- **缓存满:** 自动清理旧图片,保留最近 10 张
- **无网络:** 提示错误,不使用缓存图片(避免重复设置)
- **多显示器:** 仅支持设置主显示器壁纸(MVP 阶段)

---

## 5. 配置与数据存储

### 配置文件结构

`~/.wallpaper-changer/config.json`:

```json
{
  "unsplash_api_key": "",
  "resolution": "1920x1080",
  "query": "nature",
  "cache_size": 10
}
```

### 目录结构

```
~/.wallpaper-changer/
├── config.json
└── cache/
    ├── wallpaper_1.jpg
    ├── wallpaper_2.jpg
    └── ...
```

---

## 6. 测试策略

### 单元测试

- 测试图片下载逻辑
- 测试缓存清理逻辑
- 测试配置读写

### 集成测试

- 模拟 API 响应测试完整流程
- 测试平台适配层(使用 mock)

### 手动测试

- 在 Windows/macOS 上实际运行测试壁纸设置
- 测试定时任务配置

---

## 7. 技术栈与依赖

### 核心依赖

```toml
[tool.poetry.dependencies]
python = "^3.8"
requests = "^2.31.0"      # HTTP 请求
click = "^8.1.0"          # CLI 框架
```

### 开发依赖

```toml
[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
pytest-mock = "^3.12.0"
black = "^23.0.0"
```

### 平台特定实现

- Windows: `ctypes` (标准库)
- macOS: `subprocess` + `osascript` (标准库)
- Linux: `subprocess` + 检测可用工具(gsettings/feh/nitrogen)

---

## 8. 项目结构

```
desktop-wallpaper-changer/
├── src/
│   └── wallpaper_changer/
│       ├── __init__.py
│       ├── __main__.py       # 入口点
│       ├── cli.py            # CLI 命令
│       ├── core.py           # 核心逻辑
│       ├── wallpaper.py      # 平台适配
│       ├── scheduler.py      # 定时任务
│       └── config.py         # 配置管理
├── tests/
│   ├── test_core.py
│   ├── test_wallpaper.py
│   └── test_scheduler.py
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## 9. 设计决策

### 为什么选择方案 A (纯 CLI + 系统定时任务)?

1. **符合 MVP 原则** - 24 小时内可完成
2. **Unix 哲学** - 做好一件事:下载并设置壁纸,定时任务交给系统
3. **零资源占用** - 不需要后台进程常驻
4. **易于维护** - 代码量少,逻辑清晰
5. **用户体验可接受** - 提供辅助命令,配置一次即可

### 关键技术选择

- **CLI 框架:** Click - 简单易用,文档完善
- **HTTP 库:** Requests - 标准选择,稳定可靠
- **配置格式:** JSON - 简单直观,Python 原生支持
- **平台适配:** 标准库优先,避免额外依赖

---

## 10. 后续扩展可能性 (非 MVP)

- 支持多显示器独立壁纸
- 支持本地图片库
- 支持更多图片源(Pexels、Pixabay 等)
- 图形界面配置工具
- 壁纸历史记录和收藏功能
