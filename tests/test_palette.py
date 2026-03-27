from framework.palette import Palette, CASTLE_PALETTE, SKYSCRAPER_PALETTE


def test_palette_has_required_keys():
    for palette in [CASTLE_PALETTE, SKYSCRAPER_PALETTE]:
        assert palette.wall is not None
        assert palette.floor is not None
        assert palette.accent is not None
        assert palette.detail is not None
        assert palette.roof is not None
        assert palette.window is not None


def test_palette_blocks_are_strings():
    p = CASTLE_PALETTE
    assert isinstance(p.wall, str)
    assert isinstance(p.floor, str)


def test_custom_palette():
    p = Palette(
        wall="diamond_block",
        floor="gold_block",
        accent="emerald_block",
        detail="lapis_block",
        roof="iron_block",
        window="glass",
    )
    assert p.wall == "diamond_block"
