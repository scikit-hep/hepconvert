from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
import uproot

from hepconvert import merge


@pytest.mark.parametrize(
    "kwargs",
    [{}, {"progress_bar": None}, {"progress_bar": False}],
    ids=["default", "none", "false"],
)
def test_merge_root_without_progress_bar(tmp_path, kwargs):
    files = []
    for name in ("first.root", "second.root"):
        path = Path(tmp_path) / name
        with uproot.recreate(path) as f:
            f.mktree("tree", {"x": np.int64})
            f["tree"].extend({"x": np.arange(5, dtype=np.int64)})
        files.append(path)

    merge.merge_root(Path(tmp_path) / "merged.root", files, **kwargs)

    with uproot.open(Path(tmp_path) / "merged.root") as f:
        assert f["tree"]["x"].array(library="np").tolist() == [0, 1, 2, 3, 4] * 2
