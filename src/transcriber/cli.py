"""CLIエントリーポイント"""

import click
from pathlib import Path
from transcriber.config import load_config


@click.group()
@click.option('-c', '--config', type=click.Path(exists=True), help='設定ファイルのパス')
@click.pass_context
def cli(ctx, config):
    """Transcriber: 録音と文字起こしCLIツール"""
    ctx.ensure_object(dict)
    ctx.obj['config_path'] = Path(config) if config else None


@cli.command()
@click.pass_context
def record(ctx):
    """録音を開始（Ctrl+Cで停止）"""
    # 遅延インポート: recordコマンド実行時のみインポート
    from transcriber.pipeline.record_pipeline import run_record_pipeline

    config = load_config(ctx.obj.get('config_path'))
    run_record_pipeline(config)


@cli.command()
@click.argument('audio_path', type=click.Path(exists=True), required=False)
@click.pass_context
def transcribe(ctx, audio_path):
    """文字起こしを実行（パス省略時は最新ファイルを自動検出）"""
    # 遅延インポート: transcribeコマンド実行時のみインポート（faster-whisperの重い読み込みを回避）
    from transcriber.pipeline.transcribe_pipeline import run_transcribe_pipeline

    config = load_config(ctx.obj.get('config_path'))
    input_path = Path(audio_path) if audio_path else None
    run_transcribe_pipeline(config, input_path)


if __name__ == '__main__':
    cli()
