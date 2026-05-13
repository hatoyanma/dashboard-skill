#!/usr/bin/env python3
"""
ダッシュボード完成時レビュー（チェックリスト 26項目を対話的に確認）

デジタル庁「ダッシュボードデザインの実践ガイドブック」のチェックリストに基づく。

使い方:
  python3 review_dashboard.py              # 対話モード
  python3 review_dashboard.py --json        # JSON結果のみ
  python3 review_dashboard.py --markdown    # Markdown チェックリスト出力
"""
import sys
import json


CHECKLIST = [
    # (カテゴリ, 質問文)
    ("利用者の体験", "利用者が判断や行動に必要な情報が提供できているか？"),
    ("利用者の体験", "データの全体像を捉えるための基準となる指標が掲載されているか？"),
    ("利用者の体験", "本当に必要な情報だけに絞り込めているか？ ほとんど使わない情報はないか？"),
    ("利用者の体験", "利用者に必要以上の操作を求めていないか？ 数回の操作で目的が達成されるか？"),
    ("利用者の体験", "利用者が迷わず必要な情報まで辿り着けるか？"),
    ("利用者の体験", "複数の利用者からのフィードバックを得て改善を重ねたか？"),

    ("デザイン", "利用者が見たい数値へ優先的に目が向くようになっているか？"),
    ("デザイン", "グラフや表の配列順序が認知しやすい（左上→右下、全体→部分）か？"),
    ("デザイン", "グラフと凡例が隣接され、対応づけがわかりやすいか？"),
    ("デザイン", "他データとの比較や時間変化で、すぐに違いに気づけるか？"),
    ("デザイン", "グラフの色数が 1〜5色程度に絞れているか？"),
    ("デザイン", "グリッドや枠線などの要素を最小限にしているか？"),
    ("デザイン", "不要な装飾・画像・3D・シャドウなどを避けているか？"),
    ("デザイン", "誰が見てもわかりやすく、誤解のないタイトル・系列名か？"),
    ("デザイン", "棒グラフの原点は 0 になっているか？"),
    ("デザイン", "データの更新日は記載されているか？"),

    ("テクニカル", "利用者の実際の環境・デバイスで問題なく表示・動作するか？"),
    ("テクニカル", "読み込み速度が遅すぎないか？（目安：3秒以内）"),

    ("データ設計", "利用者の目的に見合ったデータだけが選ばれているか？"),
    ("データ設計", "利用者が見たいレベルまでデータを分解できるか？"),
    ("データ設計", "必要な頻度でデータが更新される仕組み・プロセスがあるか？"),
    ("データ設計", "比較できる数値（目標値・前年値・平均値）が掲載されているか？"),
    ("データ設計", "データ定義を参照できるか？"),

    ("アクセシビリティ", "色だけでグラフの情報を識別していないか？"),
    ("アクセシビリティ", "グラフに代替テキスト（alt / aria-label）を付与しているか？"),
    ("アクセシビリティ", "データファイル（Excel / CSV）を公開しているか？（公開ダッシュボードの場合）"),
    ("アクセシビリティ", "要約テキストを公開しているか？（公開ダッシュボードの場合）"),
]


def interactive() -> dict:
    print("=" * 60)
    print("ダッシュボード完成時レビュー")
    print(f"全 {len(CHECKLIST)} 項目")
    print("=" * 60)
    print("回答: y=OK / n=NG / s=スキップ / q=中断")
    print()

    results = []
    last_cat = None
    for i, (cat, q) in enumerate(CHECKLIST, 1):
        if cat != last_cat:
            print(f"\n--- [{cat}] ---")
            last_cat = cat
        while True:
            ans = input(f"{i:2d}. {q}\n    > ").strip().lower()
            if ans in ('y', 'yes', 'ok'):
                results.append({"category": cat, "question": q, "result": "OK"})
                break
            elif ans in ('n', 'no', 'ng'):
                note = input("    NG の理由・改善メモ: ").strip()
                results.append({"category": cat, "question": q, "result": "NG", "note": note})
                break
            elif ans in ('s', 'skip'):
                results.append({"category": cat, "question": q, "result": "SKIP"})
                break
            elif ans in ('q', 'quit'):
                print("中断しました。")
                return summarize(results, partial=True)
            else:
                print("    → y / n / s / q のいずれかで回答してください。")

    return summarize(results)


def summarize(results: list, partial: bool = False) -> dict:
    total = len(results)
    ok = sum(1 for r in results if r["result"] == "OK")
    ng = sum(1 for r in results if r["result"] == "NG")
    skip = sum(1 for r in results if r["result"] == "SKIP")

    print()
    print("=" * 60)
    print("レビュー結果")
    print("=" * 60)
    print(f"  確認済み: {total} / {len(CHECKLIST)}{'（中断）' if partial else ''}")
    print(f"  OK    : {ok}")
    print(f"  NG    : {ng}")
    print(f"  SKIP  : {skip}")
    if total > 0:
        print(f"  達成率: {ok / total * 100:.1f}%")

    if ng > 0:
        print("\n要対応:")
        for r in results:
            if r["result"] == "NG":
                print(f"  - [{r['category']}] {r['question']}")
                if r.get("note"):
                    print(f"    メモ: {r['note']}")

    return {
        "total": total,
        "ok": ok,
        "ng": ng,
        "skip": skip,
        "items": results,
    }


def markdown_output() -> None:
    print("# ダッシュボードレビューチェックリスト")
    print()
    last_cat = None
    for cat, q in CHECKLIST:
        if cat != last_cat:
            print(f"\n## {cat}")
            print()
            last_cat = cat
        print(f"- [ ] {q}")


def main(argv: list[str]) -> int:
    if "--markdown" in argv:
        markdown_output()
        return 0
    if "--json" in argv:
        # 非対話：JSON 出力（自動テスト用）
        print(json.dumps([{"category": c, "question": q} for c, q in CHECKLIST], ensure_ascii=False, indent=2))
        return 0

    result = interactive()
    if "--save" in argv:
        idx = argv.index("--save") + 1
        if idx < len(argv):
            with open(argv[idx], 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            print(f"\n結果を {argv[idx]} に保存しました。")
    return 0 if result["ng"] == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
