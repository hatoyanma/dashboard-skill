# Changelog

このプロジェクトの変更履歴。形式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) に準拠。
バージョニングは [SemVer](https://semver.org/lang/ja/) に従う。

## [Unreleased]

## [0.1.0] — 2026-05-13

### 追加 (Added)
- 初回リリース。
- `SKILL.md` — Claude Code Skill としての発動条件・全体フロー定義。
- `references/` 配下に8本の設計原則ドキュメント:
  - 01-requirements: 5W1H・要件整理・制約条件
  - 02-information-design: 載せる情報の4原則・設計の原則
  - 03-layout: 視線フロー・6分割グリッド・配置パターン
  - 04-graph-selection: 4基本グラフと選び方の決定木
  - 05-color-palette: 7系統 × 6トーン HEX値・セマンティック
  - 06-dos-and-donts: Do's/Don'ts 10項目
  - 07-accessibility: コントラスト比・色覚多様性・代替手段
  - 08-checklist: 完成時レビュー26項目
- `templates/html-echarts/` — HTML+ECharts ダッシュボード雛形:
  - `index.html`: 6分割グリッド + KPI + 折れ線 + 円 + 棒 + 表
  - `palette.css`: 7系統HEX を CSS 変数化、Noto Sans JP
  - `echarts-theme.json`: ECharts 用デザインテーマ
- `templates/requirements-worksheet.md` — 要件定義ワークシート
- `scripts/check_contrast.py` — コントラスト比 (3:1 / 4.5:1 / 7:1) 自動判定
- `scripts/review_dashboard.py` — チェックリスト26項目を対話確認（md/json 出力対応）
- `README.md` — 情報源・作成情報・設計思想・使い方
- `LICENSE` — MIT (コード) + CC BY 4.0 (ドキュメント) のデュアルライセンス

### 設計判断 (Decisions)
- 提示型ダッシュボードのみに対象を絞った（探索型は別スキルで対応）。
- 出力技術は HTML+ECharts に絞った（GUI ツールは Claude 不向き）。
- 日本語フォントは Noto Sans JP（デジタル庁デザインシステム準拠）を採用。
- progressive disclosure：SKILL.md は薄く、詳細を references/ に分割。
