from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from src import character


def _white_bg_cat(path: Path) -> None:
    img = Image.new("RGB", (100, 100), "white")
    d = ImageDraw.Draw(img)
    d.ellipse([20, 20, 80, 80], fill="white", outline=(60, 40, 30), width=4)  # 中も白い（輪郭で守られる）
    img.save(path)


def test_white_background_becomes_transparent_but_inside_stays(tmp_path: Path):
    p = tmp_path / "cat_cheer.png"
    _white_bg_cat(p)
    out = np.array(character.remove_white_background(Image.open(p)))
    h, w = out.shape[:2]
    assert out[h // 2, w // 2, 3] == 255  # キャラの中の白は残る
    assert out[0, 0, 3] == 0 or out.shape[0] < 100  # 外側は透明（または切り取られる）


def test_fallback_to_existing_pose(tmp_path: Path):
    _white_bg_cat(tmp_path / "cat_point.png")
    img = character.draw("cheer", 200, folder=tmp_path)  # cheer が無いので point を使う
    assert img.height == 200


def test_pose_for_sections():
    assert character.pose_for("hook", "surprised") == "surprised"
    assert character.pose_for("points", "happy", "賃貸のままでOK？") == "house"
    assert character.pose_for("points", "happy", "ロボット") == "cheer"


def test_real_assets_cover_every_section():
    for section in ("hook", "news", "why", "points", "you", "action", "closing", "cta"):
        img = character.draw(character.pose_for(section, "normal"), 300)
        assert img.height == 300 and img.mode == "RGBA"
