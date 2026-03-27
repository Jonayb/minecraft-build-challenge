from dataclasses import dataclass


@dataclass(frozen=True)
class Palette:
    """A named collection of block types for a build style."""
    wall: str
    floor: str
    accent: str
    detail: str
    roof: str
    window: str


CASTLE_PALETTE = Palette(
    wall="stone_bricks",
    floor="polished_andesite",
    accent="mossy_stone_bricks",
    detail="chiseled_stone_bricks",
    roof="dark_oak_planks",
    window="glass_pane",
)

SKYSCRAPER_PALETTE = Palette(
    wall="light_gray_concrete",
    floor="polished_blackstone",
    accent="cyan_concrete",
    detail="iron_block",
    roof="smooth_stone_slab",
    window="light_blue_stained_glass_pane",
)
