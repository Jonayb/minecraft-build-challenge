from unittest.mock import MagicMock, patch
from pyglm.glm import ivec3
from framework.builder import BuildContext
from framework.palette import CASTLE_PALETTE


def _mock_editor():
    editor = MagicMock()
    return editor


def test_build_context_origin_offset():
    editor = _mock_editor()
    ctx = BuildContext(editor, origin=ivec3(100, 64, 200), palette=CASTLE_PALETTE)
    assert ctx.world_pos(0, 0, 0) == ivec3(100, 64, 200)
    assert ctx.world_pos(5, 10, 3) == ivec3(105, 74, 203)


def test_place_block():
    editor = _mock_editor()
    ctx = BuildContext(editor, origin=ivec3(0, 64, 0), palette=CASTLE_PALETTE)
    ctx.place(0, 0, 0, "stone")
    editor.placeBlock.assert_called_once()
    call_args = editor.placeBlock.call_args
    assert call_args[0][0] == ivec3(0, 64, 0)


@patch("framework.builder.placeCuboid")
def test_fill(mock_place_cuboid):
    editor = _mock_editor()
    ctx = BuildContext(editor, origin=ivec3(10, 64, 10), palette=CASTLE_PALETTE)
    ctx.fill(0, 0, 0, 4, 4, 4, "stone_bricks")
    mock_place_cuboid.assert_called_once()
    call_args = mock_place_cuboid.call_args
    assert call_args[0][1] == ivec3(10, 64, 10)
    assert call_args[0][2] == ivec3(14, 68, 14)


@patch("framework.builder.placeCuboidHollow")
def test_hollow_box(mock_place_hollow):
    editor = _mock_editor()
    ctx = BuildContext(editor, origin=ivec3(0, 64, 0), palette=CASTLE_PALETTE)
    ctx.hollow_box(0, 0, 0, 10, 5, 10, "stone_bricks")
    mock_place_hollow.assert_called_once()
    call_args = mock_place_hollow.call_args
    assert call_args[0][1] == ivec3(0, 64, 0)
    assert call_args[0][2] == ivec3(10, 69, 10)
