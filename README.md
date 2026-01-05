# Transcriber

Mac向け「録音」と「文字起こし」を分離したCLIツール

## 特徴

- **メモリ上で録音処理**: WAVファイルをディスクに書き込まず、容量節約
- **高圧縮OPUS出力**: 16kbps VBRで長時間録音も軽量保存（1時間で約7MB）
- **分離アーキテクチャ**: 録音と文字起こしを独立したパイプラインで実行
- **遅延インポート**: 録音コマンドは即座に起動（faster-whisperは文字起こし時のみロード）
- **faster-whisper対応**: 高精度な日本語文字起こし（large-v3モデル）
- **柔軟な設定**: YAML設定ファイルで簡単カスタマイズ

## 前提条件

### 1. BlackHole のインストール

```bash
brew install blackhole-2ch
```

### 2. Audio MIDI設定

- `/Applications/Utilities/Audio MIDI Setup.app` を開く
- 「複数出力装置」を作成し、BlackHole 2ch を含める
- システムサウンド出力をこの複数出力装置に設定

### 3. ffmpeg のインストール

```bash
brew install ffmpeg
```

### 4. Python 仮想環境の作成

```bash
python3 -m venv venv
source venv/bin/activate
```

## インストール

```bash
# パッケージのインストール
pip install -e .

# 設定ファイルの作成（必須ではないが推奨）
cp config.example.yaml config.yaml
```

これで `transcriber` コマンドが使えるようになります。

## 使い方

### 録音

```bash
transcriber record
```

- **即座に起動**: faster-whisperなどの重いモジュールは読み込まれません
- Ctrl+C で停止
- **録音データはメモリ上で処理され、設定に応じてファイル保存**
  - デフォルト: `records/session_YYYYmmdd_HHMMSS.opus` のみ生成
  - `save_wav: false` の場合、WAVファイルはディスクに一切書き込まれません（容量節約）
  - WAVも保存したい場合は `config.yaml` で `save_wav: true` に設定

### 文字起こし

```bash
# 最新の録音ファイルを自動検出
transcriber transcribe

# 特定のファイルを指定
transcriber transcribe path/to/audio.wav
```

- **初回起動時**: faster-whisperモデル（約3GB）をダウンロード
- **2回目以降**: キャッシュから読み込み
- `transcripts/` に `.txt` と `.srt` が出力されます

### 設定ファイルの使用

```bash
# カレントディレクトリの config.yaml を自動検出
transcriber record

# 明示的に指定
transcriber -c my_config.yaml record
```

## 設定

### 設定ファイルについて

- **`config.example.yaml`**: サンプル設定ファイル（テンプレート）
- **`config.yaml`**: 実際に使用する設定ファイル（作成する必要あり）

### 設定ファイルの作成

```bash
cp config.example.yaml config.yaml
```

コピー後、必要に応じて `config.yaml` を編集してください。

### 設定ファイルの読み込み優先順位

1. `-c` オプションで明示指定されたファイル
2. カレントディレクトリの `config.yaml`
3. カレントディレクトリの `config.yml`
4. **どれも見つからない場合はデフォルト設定を使用**

デフォルト設定でも動作しますが、デバイス名（`record.mac_input_name`）などを変更したい場合は `config.yaml` を作成してください。

### 主な設定項目

- **`record.mac_input_name`**: 録音デバイス名（例: "BlackHole 2ch"）
- **`record.save_wav`**: WAVファイルを保存するか（`true`/`false`、デフォルト: `false`）
- **`record.save_opus`**: OPUSファイルを保存するか（`true`/`false`、デフォルト: `true`）
- **`asr.whisper_model`**: Whisperモデル（`large-v3`, `medium`, `small` など）
- **`asr.output_formats`**: 出力フォーマット（`["txt", "srt"]`）

**容量の目安（1時間の録音）:**
- WAV (16kHz mono): 約 115MB
- OPUS (16kbps): 約 7MB（約16分の1）

**メモリ使用量:**
- 録音中はメモリ上にデータを保持します
- 1時間録音で約 115MB のメモリを使用
- `save_wav: false` の場合、OPUS変換後にメモリは解放されます

**技術的な実装:**
- **遅延インポート**: `transcriber record` は録音関連モジュールのみを読み込み、即座に起動
- `transcriber transcribe` 実行時に初めて faster-whisper を読み込むため、録音時は軽量
- メモリ上でWAVデータを保持し、ffmpegの標準入力経由でOPUS変換（ディスクI/O削減）

## 出力ファイル

- **録音**:
  - デフォルト: `records/session_YYYYmmdd_HHMMSS.opus`
  - `save_wav: true` の場合: `.wav` も保存
- **文字起こし**: `transcripts/{ファイル名}.{txt,srt}`

## トラブルシュート

### デバイス名が見つからない

```bash
python -c "import pyaudio; p=pyaudio.PyAudio(); [print(f'{i}: {p.get_device_info_by_index(i)[\"name\"]}') for i in range(p.get_device_count())]"
```

で利用可能なデバイス名を確認し、`config.yaml` の `record.mac_input_name` に設定してください。

### ffmpeg が見つからない

```bash
which ffmpeg
```

で確認し、インストールされていなければ `brew install ffmpeg` を実行してください。

### faster-whisper のモデルダウンロードに時間がかかる

初回実行時は large-v3 モデル（約3GB）をダウンロードするため時間がかかります。

### メモリ不足

`config.yaml` で `asr.whisper_model` を `medium` や `small` に変更してください。
