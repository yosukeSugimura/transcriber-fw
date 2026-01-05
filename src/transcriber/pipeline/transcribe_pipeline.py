"""文字起こしパイプライン"""

from pathlib import Path
from transcriber.paths import find_latest_audio, ensure_dir
from transcriber.asr.normalize import normalize_audio
from transcriber.asr.whisper_fw import transcribe_with_whisper
from transcriber.asr.formats import save_txt, save_srt


def run_transcribe_pipeline(config: dict, input_path: Path | None = None) -> None:
    """文字起こしパイプラインを実行"""
    asr_cfg = config['asr']
    rec_cfg = config['record']

    # 入力ファイル決定
    if input_path is None:
        input_path = find_latest_audio(rec_cfg['out_dir'])
        if input_path is None:
            print(f"\n❌ エラー: {rec_cfg['out_dir']} に音声ファイルが見つかりません")
            return
        print(f"\n🔍 最新ファイルを検出: {input_path}")
    else:
        print(f"\n📂 指定ファイル: {input_path}")

    # 音声正規化
    print("🔄 音声を正規化中（mono 16kHz WAV）...")
    normalized = normalize_audio(input_path)

    try:
        # 文字起こし
        segments = transcribe_with_whisper(
            normalized,
            model_name=asr_cfg['whisper_model'],
            language=asr_cfg['language'],
            initial_prompt=asr_cfg['initial_prompt'],
            beam_size=asr_cfg['beam_size'],
            temperature=asr_cfg['temperature']
        )

        # 出力
        out_dir = ensure_dir(asr_cfg['out_dir'])
        stem = input_path.stem

        for fmt in asr_cfg['output_formats']:
            if fmt == 'txt':
                save_txt(segments, out_dir / f"{stem}.txt")
            elif fmt == 'srt':
                save_srt(segments, out_dir / f"{stem}.srt")

        print("\n✅ 文字起こしパイプライン完了")

    finally:
        # 一時ファイル削除
        if normalized.exists():
            normalized.unlink()
