# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## プロジェクト概要

LLM API を試験するためのリポジトリ。主に Python で実装する方針。

## 開発環境とコマンド

### Python 環境
- Python で実装する際は、プロジェクトルートまたは適切なサブディレクトリに実装ファイルを配置
- 依存関係管理には requirements.txt または pyproject.toml を使用予定

### 実行方法
```bash
# 個別の Python スクリプトを実行
python <script_name>.py

# OpenAI API を使用する場合、環境変数が必要
export OPENAI_API_KEY="your-api-key"
```

## アーキテクチャ

### ディレクトリ構造
- `OpenAI/docs/`: OpenAI API 関連のドキュメントとサンプルコード
  - 現在は Structured Outputs 機能のサンプルコードが記載されている

### API テストの方針
- 各 LLM プロバイダー（OpenAI、Anthropic など）ごとにディレクトリを分けることを想定
- サンプルコードはまず docs/ ディレクトリにドキュメントとして記載
- 実装コードは各プロバイダーディレクトリの適切な場所に配置

### 機密情報の扱い
- `.gitignore` に `.mcp.json` が含まれている
- API キーなどの機密情報は環境変数で管理
