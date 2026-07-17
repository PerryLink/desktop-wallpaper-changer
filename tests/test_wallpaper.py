import pytest
from unittest.mock import patch, MagicMock
from pathlib import Path
from wallpaper_changer.wallpaper import set_wallpaper


@patch("platform.system", return_value="Windows")
def test_set_wallpaper_windows(mock_platform, tmp_path):
    image_path = tmp_path / "test.jpg"
    image_path.write_bytes(b"fake")

    mock_windll = MagicMock()
    with patch("ctypes.windll", mock_windll, create=True):
        set_wallpaper(str(image_path))
        mock_windll.user32.SystemParametersInfoW.assert_called_once()


@patch("platform.system", return_value="Darwin")
@patch("subprocess.run")
def test_set_wallpaper_macos(mock_run, mock_platform, tmp_path):
    image_path = tmp_path / "test.jpg"
    image_path.write_bytes(b"fake")
    set_wallpaper(str(image_path))
    mock_run.assert_called_once()
    cmd = mock_run.call_args[0][0]
    assert cmd[0] == "osascript"


@patch("platform.system", return_value="Linux")
@patch("subprocess.run")
def test_set_wallpaper_linux_gsettings(mock_run, mock_platform, tmp_path):
    image_path = tmp_path / "test.jpg"
    image_path.write_bytes(b"fake")
    set_wallpaper(str(image_path))
    mock_run.assert_called_once()
    cmd = mock_run.call_args[0][0]
    assert "gsettings" in cmd


@patch("platform.system", return_value="FreeBSD")
def test_set_wallpaper_unsupported_os(mock_platform, tmp_path):
    image_path = tmp_path / "test.jpg"
    image_path.write_bytes(b"fake")
    with pytest.raises(OSError, match="不支持"):
        set_wallpaper(str(image_path))
