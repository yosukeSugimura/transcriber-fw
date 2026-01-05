"""音声録音（PyAudio RawInputStream）"""

import pyaudio
import wave
import numpy as np
from pathlib import Path
import io


def record_audio_to_memory(device_index: int, sample_rate: int) -> bytes:
    """
    2chステレオをモノラルにダウンミックスしてメモリ上にWAVデータを保存
    Ctrl+Cで停止
    """
    CHUNK = 1024
    CHANNELS = 2  # BlackHole 2ch
    FORMAT = pyaudio.paInt16

    p = pyaudio.PyAudio()

    print(f"\n🎙️  録音開始")
    print("   Ctrl+C で停止してください...\n")

    stream = p.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=sample_rate,
        input=True,
        input_device_index=device_index,
        frames_per_buffer=CHUNK
    )

    frames = []

    try:
        while True:
            data = stream.read(CHUNK, exception_on_overflow=False)
            # ステレオ→モノラル変換（平均化）
            audio_data = np.frombuffer(data, dtype=np.int16)
            stereo = audio_data.reshape(-1, CHANNELS)
            mono = stereo.mean(axis=1).astype(np.int16)
            frames.append(mono.tobytes())

    except KeyboardInterrupt:
        print("\n⏹️  録音を停止しました")

    finally:
        stream.stop_stream()
        stream.close()

        # メモリ上にWAVファイルを作成
        wav_buffer = io.BytesIO()
        with wave.open(wav_buffer, 'wb') as wf:
            wf.setnchannels(1)  # モノラル
            wf.setsampwidth(p.get_sample_size(FORMAT))
            wf.setframerate(sample_rate)
            wf.writeframes(b''.join(frames))

        p.terminate()

        wav_buffer.seek(0)
        return wav_buffer.read()


def save_wav_from_bytes(wav_data: bytes, output_path: Path) -> None:
    """メモリ上のWAVデータをファイルに保存"""
    with open(output_path, 'wb') as f:
        f.write(wav_data)
    print(f"✓ WAVファイルを保存しました: {output_path}")
