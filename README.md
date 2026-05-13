# dashboard — Claude Code Skill

デジタル庁「[ダッシュボードデザインの実践ガイドブック](https://www.digital.go.jp/resources/dashboard-guidebook)」(2026年3月31日更新版) の設計原則を **Claude Code Skill** として実装したもの。

`「ダッシュボード作って」` `「KPI 可視化したい」` `「グラフの選び方教えて」` などの依頼に対し、Claude が自動的にこのスキルを発動して、ガイドブック準拠の HTML+ECharts ダッシュボードを生成・レビューします。

---

## このスキルでできること

| ユースケース | 動作 |
|---|---|
| **新規作成** | 5W1H ヒアリング → 情報整理 → 6分割グリッドにレイアウト → HTML+ECharts 生成 |
| **既存レビュー** | チェックリスト26項目で診断、Do's/Don'ts 違反を指摘 |
| **コントラスト判定** | HEX 値からアクセシビリティ基準（3:1 / 4.5:1 / 7:1）を自動判定 |
| **グラフ選定支援** | 4基本グラフ（折れ線/棒/面/円）から決定木でレコメンド |
| **カラーパレット提供** | デジタル庁準拠の7系統 × 6トーン HEX値、セマンティックカラー |

---

## インストール

### Claude Code のスキルディレクトリに配置

```bash
# 個人グローバル（推奨：すべてのプロジェクトで有効）
git clone https://github.com/<YOUR_GITHUB_USERNAME>/dashboard-skill.git \
  ~/.claude/skills/dashboard

# プロジェクト単位で有効化したい場合
git clone https://github.com/<YOUR_GITHUB_USERNAME>/dashboard-skill.git \
  ./.claude/skills/dashboard
```

配置後、Claude Code を再起動すると `dashboard` スキルが自動認識されます。

### 動作確認

```bash
# Claude Code 上で次のように依頼すると発動します
> 営業部の月次売上ダッシュボードを作って
> このダッシュボードをレビューして
> このグラフの色はアクセシビリティ的に大丈夫？
```

---

## ファイル構成

```
dashboard/
├── SKILL.md                          ← スキル発動条件・全体フロー
├── README.md                         ← このファイル
├── LICENSE                           ← デュアルライセンス（MIT + CC BY 4.0）
├── references/                       ← 設計原則ドキュメント（8本）
│   ├── 01-requirements.md            5W1H・要件整理・制約条件
│   ├── 02-information-design.md      載せる情報の4原則・設計の原則
│   ├── 03-layout.md                  視線フロー・6分割グリッド・配置パターン
│   ├── 04-graph-selection.md         4基本グラフと選び方の決定木
│   ├── 05-color-palette.md           7系統 × 6トーン HEX値・セマンティック
│   ├── 06-dos-and-donts.md           Do's/Don'ts 10項目（具体例つき）
│   ├── 07-accessibility.md           コントラスト比・色覚多様性・代替手段
│   └── 08-checklist.md               完成時レビュー 26項目
├── templates/
│   ├── html-echarts/
│   │   ├── index.html                6分割グリッド + ECharts 雛形
│   │   ├── palette.css               7系統HEXをCSS変数化・Noto Sans JP
│   │   └── echarts-theme.json        ECharts用デザインテーマ
│   └── requirements-worksheet.md     要件定義ワークシート
└── scripts/
    ├── check_contrast.py             コントラスト比判定 (WCAG 2.1)
    └── review_dashboard.py           チェックリスト26項目を対話確認
```

---

## 情報源（出典）

### 一次資料

このスキルは以下の公開資料を一次情報源として参照しています。

| 名称 | 発行元 | URL | ライセンス |
|---|---|---|---|
| **ダッシュボードデザインの実践ガイドブック** (2026年3月31日更新, 59ページ) | デジタル庁 (Digital Agency of Japan) | [digital.go.jp/resources/dashboard-guidebook](https://www.digital.go.jp/resources/dashboard-guidebook) | 政府標準利用規約 (第2.0版) / CC BY 4.0 互換 |
| デジタル庁デザインシステムβ版 — カラーパレット・アクセシビリティ | デジタル庁 | [design.digital.go.jp](https://design.digital.go.jp/) | 同上 |

特に以下の章を反映：

- 第1章「ダッシュボードとは」— 提示型/探索型の二類型（**本スキルは提示型のみ対象**）
- 第2章「要件の整理」— 5W1H・制約条件
- 第3章「プロトタイピング」— 載せる情報の4原則・設計の原則・16:9/6分割グリッド
- 第4章「情報表現のポイント」— 4基本グラフ・カラーパレット・Do's/Don'ts
- 第5章「実装」— チェックリスト・アクセシビリティ対応

### 参照規格

- **WCAG 2.1**（W3C 勧告）— アクセシビリティ基準
- **JIS X 8341-3:2016**（高齢者・障害者等配慮設計指針）

---

## 作成情報

| 項目 | 内容 |
|---|---|
| **作成モデル** | Claude Opus 4.7 (`claude-opus-4-7`) |
| **作成環境** | Claude Code (Anthropic 公式 CLI) |
| **作成日** | 2026-05-13 |
| **作成者** | [@hatoyanma](https://github.com/hatoyanma) — Claude Code との協働で執筆 |
| **言語** | 日本語 |
| **対象 Claude Code バージョン** | Skill 機能対応版（SKILL.md frontmatter 仕様準拠） |

---

## 設計思想

このスキルを設計する上で守った原則。コントリビュート時もこの方針を踏襲してください。

### 1. 範囲を絞る（提示型のみ）

ガイドブックは **提示型** と **探索型** の2類型を扱うが、本スキルは**提示型のみに限定**した。理由：

- 探索型はドメイン知識を前提とし、設計の自由度が広すぎる
- スキルは「迷いなく適用できる」ことが価値であり、選択肢が増えるとガイダンスが薄まる
- 提示型に絞ることで Do's/Don'ts が明確に効く

将来探索型を追加する場合は別スキル `dashboard-exploratory` として分離する。

### 2. progressive disclosure（段階的情報開示）

`SKILL.md` には**発動条件と全体フローの骨子のみ**を書き、詳細は `references/0X-*.md` に分割している。

- Claude は最初に SKILL.md だけを読む（コンテキスト節約）
- 必要に応じて該当 reference のみ読み込む
- 26項目チェックや具体的 HEX 値など、参照頻度の低い情報は別ファイルに退避

これは Anthropic の公式 Skill 設計ガイドにも合致する考え方。

### 3. ツール非依存の原則 + 第一候補の明示

設計原則は技術非依存だが、**実装テンプレートは HTML+ECharts のみ**に絞った。理由：

| 検討した技術 | 採否 | 理由 |
|---|---|---|
| **HTML + ECharts** | ✅ 採用 | 1ファイルで完結、CDN で即動く、Claude がコード生成可能 |
| Streamlit + Plotly | ❌ 不採用 | Python 環境前提、シンプルさを犠牲 |
| Power BI / Tableau | ❌ 不採用 | GUI 必須、Claude が `.pbix` を生成不可 |
| Observable / D3.js | ❌ 不採用 | 学習コスト高、提示型には過剰 |
| Markdown + Mermaid | ❌ 不採用 | 動的データに不向き |

「Power BI 用に値を出して」と明示された場合のみ、設計値（HEX/数値）を提示し、ファイルは生成しない方針を SKILL.md に明記。

### 4. アクセシビリティを前提に組み込む

「後付けでなく前提として」配色・グラフ・テンプレートに組み込んだ：

- カラーパレットの 600 番台が **コントラスト比 3:1** を満たすよう選定（CSS 変数化済み）
- ECharts テーマで `aria.enabled: true` と `decal.show: true`（模様）をデフォルト有効化
- HTML テンプレートに `aria-label` / `aria-labelledby` を全カードに付与
- `scripts/check_contrast.py` で機械的に判定可能

### 5. 日本語ファースト

- フォント：**Noto Sans JP**（デジタル庁デザインシステム準拠）
- 数値表示：`font-feature-settings: "tnum" 1, "palt" 1`（等幅数字・プロポーショナル）
- すべての reference と SKILL.md を日本語で執筆
- Claude へのプロンプトキーワード（「ダッシュボード作って」等）も日本語

### 6. レビュー可能であることの徹底

完成後の品質保証のため：

- 26項目チェックリスト（`references/08-checklist.md` + 対話 CLI）
- Do's/Don'ts に Don't 例も併記（避け方が分かるように）
- コントラスト比は自動検証スクリプトで定量判定

---

## 使い方の例

### 例1：新規ダッシュボードを作る

```
あなた: 店舗別の月次売上ダッシュボードを作って。20店舗、東京と大阪エリアに分かれてる。

Claude: （dashboard スキル発動）まず要件を整理させてください。
        Why（見る目的）：店舗別の売上未達リスクを早期に把握する、で合っていますか？
        Who（見る人）：エリアマネージャ？本部？
        ...
```

### 例2：既存をレビュー

```
あなた: index.html を見てチェックリストでレビューして

Claude: （references/08-checklist.md を読み込み）26項目で診断します。
        ❌ 棒グラフの原点が 100 になっています（項目: 棒グラフ原点は0か）
        ❌ 色だけで分類しています（項目: 色のみで分類していないか）
        ...
```

### 例3：コントラスト判定

```bash
python3 scripts/check_contrast.py "#3460FB" "#FFFFFF"
# → contrast ratio: 4.99:1
#    グラフ色面 (3:1 以上)         : ✅ OK
#    通常テキスト AA (4.5:1 以上)  : ✅ OK
```

---

## アンチパターン（スキルが警告する内容）

- 棒グラフの原点を 0 以外にする
- 円グラフを 6 分類以上で使う
- 3D 表現・ドロップシャドウ・グラデーション装飾
- 色のみで凡例を識別させる
- タイトルに「グラフ」「データ」など中身を表さない単語のみ
- 探索型ダッシュボードの依頼（本スキルは提示型専用と伝え、要件再確認を促す）

---

## ライセンス

このリポジトリは **デュアルライセンス** です：

- **ソースコード**（`templates/`, `scripts/`）：MIT License
- **ドキュメント**（`references/`, `SKILL.md`, `README.md`）：CC BY 4.0
  - 原典であるデジタル庁ガイドブックの利用規約（政府標準利用規約 2.0 / CC BY 4.0 互換）を踏襲

詳細は [`LICENSE`](./LICENSE) を参照。

### 帰属表記の例（CC BY 4.0）

このスキルのドキュメント部分を再利用する場合：

> Based on "Dashboard Design Guidebook" by Digital Agency of Japan (2026), licensed under CC BY 4.0.
> Adapted as a Claude Code Skill by @hatoyanma, 2026.

---

## コントリビュート

Issue や Pull Request は歓迎します。設計思想（上記）を踏襲してください。

特に歓迎する貢献：

- 新しい業界向けの要件定義テンプレ（医療・教育・自治体など）
- カラーパレットの拡張（他のドメイン向け）
- スクリーンリーダー検証レポート
- 他言語版（英語など）の `SKILL.md` / `references/`

特に**慎重に検討**する貢献：

- 新しいグラフタイプの追加（4基本型で多くのケースをカバーできる設計）
- 探索型ダッシュボード機能（別スキルとして分離が望ましい）
- Power BI / Tableau ファイル生成（コード化困難）

---

## 関連プロジェクト

- [Anthropic Claude Code](https://github.com/anthropics/claude-code) — このスキルのホスト環境
- [デジタル庁デザインシステム](https://design.digital.go.jp/) — カラー・タイポグラフィの原典
- [Apache ECharts](https://echarts.apache.org/) — 採用したグラフライブラリ
- [Noto Sans JP](https://fonts.google.com/noto/specimen/Noto+Sans+JP) — 採用した日本語フォント

---

## 謝辞

- **デジタル庁** — 公開ガイドブックの執筆と CC BY ライセンスでの提供
- **Anthropic** — Claude Code Skill 機能の提供
- **Apache ECharts コミュニティ** — オープンソースのグラフライブラリ

---

🤖 Generated with [Claude Code](https://claude.com/claude-code) — Co-authored with Claude Opus 4.7
