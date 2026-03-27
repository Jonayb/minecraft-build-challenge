from unittest.mock import MagicMock
from pyglm.glm import ivec3
from framework.builder import BuildContext
from framework.palette import CASTLE_PALETTE


def _ctx():
    editor = MagicMock()
    return BuildContext(editor, origin=ivec3(0, 64, 0), palette=CASTLE_PALETTE)


def test_arch_import():
    from framework.geometry import arch
    assert callable(arch)


def test_crenellations_import():
    from framework.geometry import crenellations
    assert callable(crenellations)


def test_pitched_roof_import():
    from framework.geometry import pitched_roof
    assert callable(pitched_roof)


def test_spiral_staircase_import():
    from framework.geometry import spiral_staircase
    assert callable(spiral_staircase)


def test_place_windows_import():
    from framework.geometry import place_windows
    assert callable(place_windows)


def test_arch_runs_without_error():
    from framework.geometry import arch
    ctx = _ctx()
    arch(ctx, 0, 0, 0, width=5, height=5, block="stone_bricks", axis="z")


def test_crenellations_runs_without_error():
    from framework.geometry import crenellations
    ctx = _ctx()
    crenellations(ctx, 0, 0, 0, length=10, block="stone_bricks", axis="x")


def test_spiral_staircase_runs_without_error():
    from framework.geometry import spiral_staircase
    ctx = _ctx()
    spiral_staircase(ctx, 0, 0, 0, height=10, radius=3, block="oak_stairs")
