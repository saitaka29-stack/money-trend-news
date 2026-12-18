from pathlib import Path

import numpy as np

from src import bgm


def test_generate_length_and_level():
    x = bgm.generate(5, style=1, seed=1)
    assert x.shape == (5 * bgm.SR, 2)
    assert 0.5 < np.max(np.abs(x)) <= 0.81  # 音割れしない大きさ


def test_styles_differ():
    a, b = bgm.generate(3, style=0), bgm.generate(3, style=1)
    assert not np.allclose(a, b)


def test_pick_prefers_user_tracks(tmp_path: Path):
    folder = tmp_path / "bgm"
    folder.mkdir()
    (folder / "README.md").write_text("x")
    made = bgm.pick(0, 2, folder, tmp_path)  # 曲が無ければ作る
    assert made.suffix == ".wav" and made.exists()
    for name in ("b.mp3", "a.mp3"):
        (folder / name).write_bytes(b"")
    assert bgm.pick(0, 2, folder, tmp_path).name == "a.mp3"
    assert bgm.pick(3, 2, folder, tmp_path).name == "b.mp3"  # 順番に切り替え
