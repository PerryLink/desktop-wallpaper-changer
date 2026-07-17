import pytest
from unittest.mock import patch, MagicMock
from wallpaper_changer.scheduler import install_scheduler, uninstall_scheduler


@patch("platform.system", return_value="Windows")
@patch("subprocess.run")
def test_install_scheduler_windows(mock_run, mock_platform):
    install_scheduler("1h")
    mock_run.assert_called_once()
    cmd = mock_run.call_args[0][0]
    assert "schtasks" in cmd
    assert "/create" in cmd
    assert "HOURLY" in cmd


@patch("platform.system", return_value="Windows")
@patch("subprocess.run")
def test_install_scheduler_windows_daily(mock_run, mock_platform):
    install_scheduler("1d")
    cmd = mock_run.call_args[0][0]
    assert "DAILY" in cmd


@patch("platform.system", return_value="Windows")
@patch("subprocess.run")
def test_install_scheduler_windows_uses_module_entry_point(mock_run, mock_platform):
    install_scheduler("1h")
    cmd = mock_run.call_args[0][0]
    task_command = cmd[cmd.index("/tr") + 1]
    assert "-m wallpaper_changer change" in task_command


@patch("platform.system", return_value="Windows")
def test_install_scheduler_rejects_unknown_interval(mock_platform):
    with pytest.raises(ValueError, match="2h"):
        install_scheduler("2h")


@patch("platform.system", return_value="Darwin")
@patch("subprocess.run")
def test_install_scheduler_macos(mock_run, mock_platform, tmp_path):
    with patch("pathlib.Path.home", return_value=tmp_path):
        install_scheduler("1h")
    mock_run.assert_called_once()
    cmd = mock_run.call_args[0][0]
    assert "launchctl" in cmd


@patch("platform.system", return_value="Linux")
def test_install_scheduler_linux_unsupported(mock_platform):
    with pytest.raises(OSError, match="cron"):
        install_scheduler("1h")


@patch("platform.system", return_value="Windows")
@patch("subprocess.run")
def test_uninstall_scheduler_windows(mock_run, mock_platform):
    uninstall_scheduler()
    mock_run.assert_called_once()
    cmd = mock_run.call_args[0][0]
    assert "schtasks" in cmd
    assert "/delete" in cmd
