# Desktop Wallpaper Changer 🖼️

自动从 Unsplash 下载高质量壁纸并设置为桌面背景。

## 特性

- 🎨 从 Unsplash 获取高质量随机壁纸
- 🖥️ 跨平台支持 (Windows / macOS / Linux GNOME)
- ⏰ 支持系统定时任务自动更换
- 🎯 可自定义搜索关键词和分辨率
- 🧹 自动清理旧缓存

## 安装

```bash
pip install wallpaper-changer
```

## 快速开始

```bash
# 立即更换一张壁纸
wallpaper change
```

运行效果：桌面瞬间从枯燥的蓝色变成一张震撼的雪山高清大图。

## 使用

### 立即更换壁纸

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

## 配置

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
| `resolution` | 图片分辨率 | `1920x1080` |
| `query` | 搜索关键词（如 nature、city、mountains） | `nature` |
| `cache_size` | 本地缓存保留数量 | `10` |

缓存图片保存在 `~/.wallpaper-changer/cache/`。

## 支持的平台

| 平台 | 状态 | 实现方式 |
|------|------|----------|
| Windows 10/11 | ✅ | `ctypes.windll.user32.SystemParametersInfoW` |
| macOS 10.14+ | ✅ | `osascript` AppleScript |
| Linux (GNOME) | ✅ | `gsettings` |

## 开发

```bash
# 克隆仓库
git clone https://github.com/yourname/desktop-wallpaper-changer
cd desktop-wallpaper-changer

# 安装依赖
poetry install

# 运行测试
poetry run pytest

# 运行工具
poetry run wallpaper change
```

## 许可证

MIT License
