"""パス管理ユーティリティ"""

from pathlib import Path
from datetime import datetime


def ensure_dir(path: str | Path) -> Path:
    """ディレクトリが存在しなければ作成"""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def generate_session_filename(out_dir: str, ext: str) -> Path:
    """session_YYYYmmdd_HHMMSS.{ext} 形式のパスを生成"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"session_{timestamp}.{ext}"
    return ensure_dir(out_dir) / filename


def find_latest_audio(directory: str) -> Path | None:
    """指定ディレクトリから最新の音声ファイルを探す"""
    dir_path = Path(directory)
    if not dir_path.exists():
        return None

    exts = ['.wav', '.opus', '.m4a', '.mp3', '.aac', '.flac']
    audio_files = [f for f in dir_path.iterdir() if f.suffix.lower() in exts]

    if not audio_files:
        return None

    return max(audio_files, key=lambda f: f.stat().st_mtime)
