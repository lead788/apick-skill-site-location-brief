#!/usr/bin/env python3
"""후보지 주변 환경 브리프 스킬 — 주소를 표준화하고 반경 안 편의시설·교통 시설을 요약해 후보지 입지 브리프를 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
