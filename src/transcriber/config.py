"""設定ファイルの読み込み"""

import yaml
from pathlib import Path
from typing import Any


DEFAULT_CONFIG = {
    'record': {
        'sample_rate': 16000,
        'mac_input_name': 'BlackHole 2ch',
        'out_dir': 'records',
        'save_wav': False,
        'save_opus': True,
        'opus_bitrate': '16k',
    },
    'asr': {
        'whisper_model': 'large-v3',
        'language': 'ja',
        'out_dir': 'transcripts',
        'output_formats': ['txt', 'srt'],
        'initial_prompt': 'これは日本語の会議音声です。句読点を補ってください。',
        'beam_size': 5,
        'temperature': 0.2,
    }
}


def find_config_file() -> Path | None:
    """カレントディレクトリからconfig.yaml/config.ymlを探す"""
    for name in ['config.yaml', 'config.yml']:
        path = Path.cwd() / name
        if path.exists():
            return path
    return None


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    """設定ファイルを読み込む。無ければデフォルト値を返す"""
    if config_path is None:
        config_path = find_config_file()

    if config_path and config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            user_config = yaml.safe_load(f) or {}
        # デフォルトとマージ
        config = DEFAULT_CONFIG.copy()
        config['record'].update(user_config.get('record', {}))
        config['asr'].update(user_config.get('asr', {}))
        print(f"✓ 設定ファイルを読み込みました: {config_path}")
        return config
    else:
        print("✓ デフォルト設定を使用します")
        return DEFAULT_CONFIG
