"""出力フォーマット（TXT / SRT）"""

from pathlib import Path


def format_timestamp_srt(seconds: float) -> str:
    """秒数をSRT形式のタイムスタンプに変換: HH:MM:SS,mmm"""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def save_txt(segments: list[dict], output_path: Path) -> None:
    """TXT形式で保存（テキストのみ）"""
    with open(output_path, 'w', encoding='utf-8') as f:
        for seg in segments:
            f.write(seg['text'] + '\n')
    print(f"✓ TXT保存: {output_path}")


def save_srt(segments: list[dict], output_path: Path) -> None:
    """SRT形式で保存（字幕形式）"""
    with open(output_path, 'w', encoding='utf-8') as f:
        for i, seg in enumerate(segments, start=1):
            start = format_timestamp_srt(seg['start'])
            end = format_timestamp_srt(seg['end'])
            f.write(f"{i}\n")
            f.write(f"{start} --> {end}\n")
            f.write(f"{seg['text']}\n\n")
    print(f"✓ SRT保存: {output_path}")
