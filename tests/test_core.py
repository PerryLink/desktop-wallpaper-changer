import pytest
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path
from wallpaper_changer.core import fetch_random_image, download_image, cleanup_cache


def test_fetch_random_image_success():
    mock_response = Mock()
    mock_response.url = "https://images.unsplash.com/photo-abc123?w=1920&h=1080"
    mock_response.raise_for_status = Mock()

    with patch("requests.get", return_value=mock_response) as mock_get:
        url = fetch_random_image("nature")
        assert url == "https://images.unsplash.com/photo-abc123?w=1920&h=1080"
        mock_get.assert_called_once()


def test_fetch_random_image_network_error():
    import requests

    with patch("requests.get", side_effect=requests.ConnectionError("no network")):
        with pytest.raises(requests.ConnectionError):
            fetch_random_image("nature")


def test_fetch_random_image_http_error_falls_back_to_picsum():
    import requests

    mock_response = Mock()
    mock_response.raise_for_status = Mock(side_effect=requests.HTTPError("503"))

    with patch("requests.get", return_value=mock_response):
        url = fetch_random_image("nature", "1280x720")
        assert url == "https://picsum.photos/1280/720"


def test_fetch_random_image_uses_unsplash_api_when_key_is_configured():
    api_response = Mock()
    api_response.raise_for_status = Mock()
    api_response.json.return_value = {
        "urls": {"raw": "https://images.unsplash.com/photo-abc"}
    }

    with patch("requests.get", return_value=api_response) as mock_get:
        url = fetch_random_image("nature", "1280x720", api_key="test-key")

    assert url == (
        "https://images.unsplash.com/photo-abc"
        "?auto=format&fit=crop&w=1280&h=720"
    )
    assert mock_get.call_args.kwargs["headers"] == {
        "Authorization": "Client-ID test-key"
    }
    assert mock_get.call_args.kwargs["params"]["query"] == "nature"


def test_parse_resolution_invalid_falls_back_to_default():
    from wallpaper_changer.core import _parse_resolution

    assert _parse_resolution("1280x720") == (1280, 720)
    assert _parse_resolution("bad") == (1920, 1080)
    assert _parse_resolution("0x1080") == (1920, 1080)


def test_download_image_success(tmp_path):
    mock_response = Mock()
    mock_response.content = b"fake_image_data"
    mock_response.raise_for_status = Mock()

    with patch("requests.get", return_value=mock_response):
        save_path = tmp_path / "test.jpg"
        download_image("https://example.com/image.jpg", save_path)
        assert save_path.exists()
        assert save_path.read_bytes() == b"fake_image_data"


def test_cleanup_cache_removes_old_files(tmp_path):
    import time

    for i in range(15):
        f = tmp_path / f"wallpaper_{i:02d}.jpg"
        f.write_bytes(b"x")
        time.sleep(0.01)

    cleanup_cache(tmp_path, keep=10)
    remaining = list(tmp_path.glob("*.jpg"))
    assert len(remaining) == 10


def test_cleanup_cache_keeps_newest(tmp_path):
    import time

    files = []
    for i in range(5):
        f = tmp_path / f"wallpaper_{i:02d}.jpg"
        f.write_bytes(f"content_{i}".encode())
        files.append(f)
        time.sleep(0.01)

    cleanup_cache(tmp_path, keep=3)
    remaining = sorted(
        tmp_path.glob("*.jpg"), key=lambda p: p.stat().st_mtime, reverse=True
    )
    assert len(remaining) == 3
    assert remaining[0].name == "wallpaper_04.jpg"
