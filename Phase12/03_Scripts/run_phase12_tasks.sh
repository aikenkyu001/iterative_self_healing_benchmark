#!/bin/bash
# Phase12のタスクをまとめて実行するスクリプト
# 引数でOllamaのURLとモデルを指定可能

# --- デフォルト値 ---
OLLAMA_URL="http://192.168.3.213:11434"
SPEC_GEN_MODEL="gemma3:12b"
CODE_GEN_MODEL="gemma3:12b"

# --- ヘルプメッセージ ---
usage() {
  echo "Usage: $0 [-u <ollama_url>] [-m <spec_gen_model>] [-c <code_gen_model>]"
  echo
  echo "Options:"
  echo "  -u <ollama_url>      OllamaサーバーのURL (デフォルト: $OLLAMA_URL)"
  echo "  -m <spec_gen_model>  仕様生成に使用するモデル (デフォルト: $SPEC_GEN_MODEL)"
  echo "  -c <code_gen_model>  コード生成に使用するモデル (デフォルト: $CODE_GEN_MODEL)"
  echo "  -h                   このヘルプメッセージを表示"
  exit 1
}

# --- 引数解析 ---
while getopts "u:m:c:h" opt; do
  case ${opt} in
    u )
      OLLAMA_URL=$OPTARG
      ;;
    m )
      SPEC_GEN_MODEL=$OPTARG
      ;;
    c )
      CODE_GEN_MODEL=$OPTARG
      ;;
    h )
      usage
      ;;
    \? )
      usage
      ;;
  esac
done
shift $((OPTIND -1))

# スクリプトのディレクトリに移動
SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
cd "$SCRIPT_DIR/../.." # プロジェクトのルートディレクトリに移動

echo "--- 実行設定 ---"
echo "Ollama URL: $OLLAMA_URL"
echo "Spec Gen Model: $SPEC_GEN_MODEL"
echo "Code Gen Model: $CODE_GEN_MODEL"
echo "--------------------"

# --task引数を省略すると、run_phase12_unified.pyが全てのタスクを実行する
python Phase12/03_Scripts/run_phase12_unified.py \
  --ollama-url "$OLLAMA_URL" \
  --model "$SPEC_GEN_MODEL" \
  --code-gen-model "$CODE_GEN_MODEL"
