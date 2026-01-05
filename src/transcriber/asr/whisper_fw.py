"""faster-whisper による文字起こし"""

from faster_whisper import WhisperModel
from pathlib import Path


def transcribe_with_whisper(
    audio_path: Path,
    model_name: str = 'large-v3',
    language: str = 'ja',
    initial_prompt: str = '',
    beam_size: int = 5,
    temperature: float = 0.2
) -> list[dict]:
    """
    faster-whisperで文字起こしを実行
    戻り値: [{'start': float, 'end': float, 'text': str}, ...]
    """
    print(f"\n🤖 Whisperモデルをロード中: {model_name}")
    model = WhisperModel(model_name, device='cpu', compute_type='int8')

    print(f"📝 文字起こし中: {audio_path.name}")

    segments, info = model.transcribe(
        str(audio_path),
        language=language,
        initial_prompt=initial_prompt if initial_prompt else None,
        beam_size=beam_size,
        temperature=temperature,
        vad_filter=False,  # 今回VADは使わない（拡張余地あり）
    )

    results = []
    for seg in segments:
        results.append({
            'start': seg.start,
            'end': seg.end,
            'text': seg.text.strip()
        })

    print(f"✓ 文字起こし完了: {len(results)} セグメント")
    return results
