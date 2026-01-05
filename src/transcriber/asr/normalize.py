"""音声ファイルの正規化（mono 16kHz WAV）"""

import subprocess
from pathlib import Path
import tempfile


def normalize_audio(input_path: Path) -> Path:
    """
    任意の音声ファイルをmono 16kHz WAVに変換
    一時ファイルとして返す（呼び出し元で削除すること）
    """
    temp_wav = Path(tempfile.mktemp(suffix='.wav'))

    cmd = [
        'ffmpeg',
        '-i', str(input_path),
        '-ar', '16000',
        '-ac', '1',
        '-y',
        str(temp_wav)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"音声正規化エラー: {result.stderr}")

    return temp_wav
