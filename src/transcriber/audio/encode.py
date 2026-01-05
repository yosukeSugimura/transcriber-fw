"""音声エンコーディング（OPUS）"""

import subprocess
from pathlib import Path


def encode_to_opus_from_bytes(wav_data: bytes, output_opus: Path, bitrate: str = '16k') -> None:
    """
    メモリ上のWAVデータをOPUSに高圧縮エンコード（標準入力経由）
    libopus / VBR on / compression_level 10
    """
    cmd = [
        'ffmpeg',
        '-i', 'pipe:0',  # 標準入力から読み込み
        '-c:a', 'libopus',
        '-b:a', bitrate,
        '-vbr', 'on',
        '-compression_level', '10',
        '-y',
        str(output_opus)
    ]

    result = subprocess.run(cmd, input=wav_data, capture_output=True)

    if result.returncode != 0:
        raise RuntimeError(f"OPUS変換エラー: {result.stderr.decode()}")

    print(f"✓ OPUSファイルを保存しました: {output_opus}")


def encode_to_opus(input_wav: Path, output_opus: Path, bitrate: str = '16k') -> None:
    """
    WAVファイルをOPUSに高圧縮エンコード
    libopus / VBR on / compression_level 10
    """
    cmd = [
        'ffmpeg',
        '-i', str(input_wav),
        '-c:a', 'libopus',
        '-b:a', bitrate,
        '-vbr', 'on',
        '-compression_level', '10',
        '-y',
        str(output_opus)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"OPUS変換エラー: {result.stderr}")

    print(f"✓ OPUSファイルを保存しました: {output_opus}")
