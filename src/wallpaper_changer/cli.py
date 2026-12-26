import click
from datetime import datetime
from .config import Config
from .core import fetch_random_image, download_image, cleanup_cache
from .wallpaper import set_wallpaper
from .scheduler import install_scheduler, uninstall_scheduler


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
        url = fetch_random_image(
            config.query, config.resolution, config.unsplash_api_key
        )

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


@cli.command("install-scheduler")
@click.option("--interval", default="1h", show_default=True, help="更换间隔 (1h, 1d)")
def install_scheduler_cmd(interval):
    """配置系统定时任务，自动定时更换壁纸"""
    try:
        install_scheduler(interval)
        click.echo(click.style(f"✓ 定时任务已配置 (间隔: {interval})", fg="green"))
    except Exception as e:
        click.echo(click.style(f"✗ 错误: {e}", fg="red"), err=True)
        raise SystemExit(1)


@cli.command("uninstall-scheduler")
def uninstall_scheduler_cmd():
    """移除系统定时任务"""
    try:
        uninstall_scheduler()
        click.echo(click.style("✓ 定时任务已移除", fg="green"))
    except Exception as e:
        click.echo(click.style(f"✗ 错误: {e}", fg="red"), err=True)
        raise SystemExit(1)
