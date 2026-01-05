"""Mac音声デバイスの検出"""

import pyaudio


def find_input_device_by_name(name: str) -> int | None:
    """デバイス名から入力デバイスのインデックスを取得"""
    p = pyaudio.PyAudio()
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if name in info['name'] and info['maxInputChannels'] > 0:
            p.terminate()
            return i
    p.terminate()
    return None


def list_input_devices():
    """利用可能な入力デバイス一覧を表示"""
    p = pyaudio.PyAudio()
    print("\n利用可能な入力デバイス:")
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            print(f"  [{i}] {info['name']}")
    p.terminate()
