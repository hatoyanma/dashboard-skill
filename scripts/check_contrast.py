#!/usr/bin/env python3
"""
コントラスト比チェッカー（WCAG 2.1 準拠）

ダッシュボードの色面vs背景、テキストvs背景のコントラスト比が
ガイドラインを満たすかを判定する。

使い方:
  python3 check_contrast.py <foreground_hex> <background_hex>
  python3 check_contrast.py "#3460FB" "#FFFFFF"
  python3 check_contrast.py 3460FB FFFFFF

戻り値:
  exit 0: WCAG AA（テキスト4.5:1）を満たす
  exit 1: 4.5:1 未満（テキスト用途では NG）

判定基準:
  - グラフ色面 vs 背景：3:1 以上
  - テキスト vs 背景：4.5:1 以上
  - 大きい文字（18pt or 14pt太字）：3:1 でも可
"""
import sys
import re


def hex_to_rgb(hex_str: str) -> tuple[int, int, int]:
    """'#3460FB' or '3460FB' -> (52, 96, 251)"""
    s = hex_str.lstrip('#').strip()
    if not re.fullmatch(r'[0-9A-Fa-f]{6}', s):
        raise ValueError(f"無効な HEX 値: {hex_str}")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    """WCAG 2.1 の相対輝度計算"""
    def channel(v: int) -> float:
        c = v / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    """2 色のコントラスト比 (1.0 〜 21.0)"""
    l1 = relative_luminance(hex_to_rgb(fg_hex))
    l2 = relative_luminance(hex_to_rgb(bg_hex))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def judge(ratio: float) -> dict:
    """判定結果を辞書で返す"""
    return {
        "ratio": round(ratio, 2),
        "chart_surface_3_1": ratio >= 3.0,       # グラフ色面
        "text_AA_4_5_1": ratio >= 4.5,           # 通常テキスト AA
        "text_AAA_7_1": ratio >= 7.0,            # 通常テキスト AAA
        "large_text_AA_3_1": ratio >= 3.0,       # 大きい文字 AA
        "large_text_AAA_4_5_1": ratio >= 4.5,    # 大きい文字 AAA
    }


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2

    fg, bg = argv[1], argv[2]
    try:
        ratio = contrast_ratio(fg, bg)
    except ValueError as e:
        print(f"エラー: {e}", file=sys.stderr)
        return 2

    result = judge(ratio)
    print(f"foreground: {fg}")
    print(f"background: {bg}")
    print(f"contrast ratio: {result['ratio']}:1")
    print()
    print("判定:")
    print(f"  グラフ色面 (3:1 以上)         : {'✅ OK' if result['chart_surface_3_1'] else '❌ NG'}")
    print(f"  通常テキスト AA (4.5:1 以上)  : {'✅ OK' if result['text_AA_4_5_1']     else '❌ NG'}")
    print(f"  通常テキスト AAA (7:1 以上)   : {'✅ OK' if result['text_AAA_7_1']      else '❌ NG'}")
    print(f"  大きい文字 AA (3:1 以上)      : {'✅ OK' if result['large_text_AA_3_1'] else '❌ NG'}")
    print(f"  大きい文字 AAA (4.5:1 以上)   : {'✅ OK' if result['large_text_AAA_4_5_1'] else '❌ NG'}")
    print()

    if not result['chart_surface_3_1']:
        print("💡 推奨対処: より濃い色を選ぶか、グラフ色面の近くに数値を併記してください。")
    elif not result['text_AA_4_5_1']:
        print("💡 大きい文字 (18pt or 14pt太字) なら使用可能。通常文字なら濃い色に変更を。")

    return 0 if result['text_AA_4_5_1'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
