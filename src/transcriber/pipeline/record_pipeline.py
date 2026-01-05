"""録音パイプライン"""

from pathlib import Path
from transcriber.audio.devices import find_input_device_by_name, list_input_devices
from transcriber.audio.record import record_audio_to_memory, save_wav_from_bytes
from transcriber.audio.encode import encode_to_opus_from_bytes
from transcriber.paths import generate_session_filename


def run_record_pipeline(config: dict) -> None:
    """録音パイプラインを実行"""
    rec_cfg = config['record']

    # デバイス検出
    device_index = find_input_device_by_name(rec_cfg['mac_input_name'])
    if device_index is None:
        print(f"\n❌ エラー: デバイス '{rec_cfg['mac_input_name']}' が見つかりません")
        list_input_devices()
        print("\nconfig.yaml の record.mac_input_name を確認してください。")
        return

    # 録音実行（メモリ上）
    wav_data = record_audio_to_memory(device_index, rec_cfg['sample_rate'])

    # ファイル名生成
    session_name = generate_session_filename(rec_cfg['out_dir'], 'opus').stem

    # WAV保存
    if rec_cfg['save_wav']:
        wav_path = Path(rec_cfg['out_dir']) / f"{session_name}.wav"
        save_wav_from_bytes(wav_data, wav_path)

    # OPUS保存
    if rec_cfg['save_opus']:
        opus_path = Path(rec_cfg['out_dir']) / f"{session_name}.opus"
        try:
            encode_to_opus_from_bytes(wav_data, opus_path, rec_cfg['opus_bitrate'])
        except RuntimeError as e:
            print(f"⚠️  OPUS変換に失敗しました: {e}")

    print("\n✅ 録音パイプライン完了")
