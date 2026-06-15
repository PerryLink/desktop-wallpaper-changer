import click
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
        raise SystemExit(1)
