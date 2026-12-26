import requests
from pathlib import Path


def fetch_random_image(
    query: str = "nature", resolution: str = "1920x1080", api_key: str = ""
) -> str:
    """从 Unsplash source 获取随机图片 URL；源不可用时回退到 Picsum。"""
    if api_key:
        official_url = _fetch_unsplash_api_url(query, resolution, api_key)
        if official_url:
            return official_url

    url = "https://source.unsplash.com/random/{}/{}".format(resolution, query)
    try:
        response = requests.get(url, allow_redirects=True, timeout=15)
        response.raise_for_status()
        return response.url
    except requests.HTTPError:
        width, height = _parse_resolution(resolution)
        return f"https://picsum.photos/{width}/{height}"


def _fetch_unsplash_api_url(
    query: str, resolution: str, api_key: str
) -> str | None:
    """Use the official Unsplash API when the user configured an API key."""
    width, height = _parse_resolution(resolution)
    try:
        response = requests.get(
            "https://api.unsplash.com/photos/random",
            params={"query": query, "orientation": "landscape"},
            headers={"Authorization": f"Client-ID {api_key}"},
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
        urls = data.get("urls") if isinstance(data, dict) else None
        if not isinstance(urls, dict):
            return None
        raw_url = urls.get("raw") or urls.get("full")
        if not raw_url:
            return None
        separator = "&" if "?" in raw_url else "?"
        return f"{raw_url}{separator}auto=format&fit=crop&w={width}&h={height}"
    except (requests.RequestException, ValueError, AttributeError):
        return None


def _parse_resolution(resolution: str) -> tuple[int, int]:
    """解析 1920x1080 形式的图片尺寸，非法时回退到 1920x1080。"""
    try:
        width, height = (int(part) for part in resolution.lower().split("x", 1))
        if width <= 0 or height <= 0:
            raise ValueError
        return width, height
    except (AttributeError, ValueError):
        return 1920, 1080


def download_image(url: str, save_path: Path) -> None:
    """下载图片到本地"""
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    save_path.write_bytes(response.content)


def cleanup_cache(cache_dir: Path, keep: int = 10) -> None:
    """清理旧缓存,保留最近的图片"""
    images = sorted(
        cache_dir.glob("*.jpg"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    for img in images[keep:]:
        img.unlink()
