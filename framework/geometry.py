"""Higher-level geometry primitives for Minecraft builds."""

import math
from framework.builder import BuildContext


def arch(ctx: BuildContext, x: int, y: int, z: int, width: int, height: int, block: str, axis: str = "z"):
    """Build an arch (semicircular opening) at the given position.
    axis: 'x' means the arch spans along x, 'z' means along z.
    """
    radius = width / 2
    for bx in range(width):
        dx = bx - radius + 0.5
        arch_y = int(math.sqrt(max(0, radius**2 - dx**2)))
        for by in range(arch_y, height):
            if axis == "z":
                ctx.place(x + bx, y + by, z, block)
            else:
                ctx.place(z, y + by, x + bx, block)


def crenellations(ctx: BuildContext, x: int, y: int, z: int, length: int, block: str, axis: str = "x", depth: int = 1):
    """Place crenellations (merlons and crenels) along a wall top."""
    for i in range(length):
        is_merlon = (i % 2) == 0
        for d in range(depth):
            if axis == "x":
                ctx.place(x + i, y, z + d, block)
                if is_merlon:
                    ctx.place(x + i, y + 1, z + d, block)
            else:
                ctx.place(x + d, y, z + i, block)
                if is_merlon:
                    ctx.place(x + d, y + 1, z + i, block)


def pitched_roof(ctx: BuildContext, x: int, y: int, z: int, width: int, length: int, block: str, axis: str = "x"):
    """Build a triangular pitched roof."""
    half = width // 2
    for layer in range(half + 1):
        for l in range(length):
            if axis == "x":
                ctx.place(x + l, y + layer, z + layer, block)
                ctx.place(x + l, y + layer, z + width - 1 - layer, block)
            else:
                ctx.place(x + layer, y + layer, z + l, block)
                ctx.place(x + width - 1 - layer, y + layer, z + l, block)


def spiral_staircase(ctx: BuildContext, cx: int, y: int, cz: int, height: int, radius: int, block: str):
    """Build a spiral staircase around a central column."""
    for i in range(height):
        ctx.place(cx, y + i, cz, "oak_log")
    for i in range(height):
        angle = (i / height) * math.pi * 2 * (height / 8)
        sx = cx + int(round(math.cos(angle) * radius))
        sz = cz + int(round(math.sin(angle) * radius))
        facing = ["east", "south", "west", "north"][i % 4]
        ctx.place(sx, y + i, sz, block, facing=facing, half="bottom")


def place_door(ctx: BuildContext, x: int, y: int, z: int, block: str = "oak_door", facing: str = "south"):
    """Place a door (lower + upper half)."""
    ctx.place(x, y, z, block, facing=facing, half="lower")
    ctx.place(x, y + 1, z, block, facing=facing, half="upper")


def place_torch_line(ctx: BuildContext, x: int, y: int, z: int, length: int, spacing: int = 3, axis: str = "x"):
    """Place wall torches along a line at regular intervals."""
    for i in range(0, length, spacing):
        if axis == "x":
            ctx.place(x + i, y, z, "wall_torch")
        else:
            ctx.place(x, y, z + i, "wall_torch")


def place_windows(ctx: BuildContext, x: int, y: int, z: int, count: int, spacing: int, block: str, axis: str = "x"):
    """Place a row of windows along a wall."""
    for i in range(count):
        offset = i * spacing
        if axis == "x":
            ctx.place(x + offset, y, z, block)
            ctx.place(x + offset, y + 1, z, block)
        else:
            ctx.place(x, y, z + offset, block)
            ctx.place(x, y + 1, z + offset, block)


def furnish_throne_room(ctx: BuildContext, x: int, y: int, z: int, width: int, length: int):
    """Furnish a throne room with throne, carpet, banners, and chandelier."""
    mid_x = x + width // 2
    mid_z = z + length // 2
    for i in range(2, length - 1):
        ctx.place(mid_x, y, z + i, "red_carpet")
        ctx.place(mid_x - 1, y, z + i, "red_carpet")
    ctx.place(mid_x, y, z + length - 2, "oak_stairs", facing="south")
    ctx.place(mid_x, y + 1, z + length - 1, "oak_slab", type="top")
    for i in range(2, width - 2, 3):
        ctx.place(x + i, y + 3, z, "red_banner")
        ctx.place(x + i, y + 3, z + length - 1, "red_banner")
    ctx.place(mid_x, y + 5, mid_z, "chain")
    ctx.place(mid_x, y + 4, mid_z, "lantern", hanging="true")
    ctx.place(mid_x - 1, y + 4, mid_z, "lantern", hanging="true")
    ctx.place(mid_x + 1, y + 4, mid_z, "lantern", hanging="true")


def furnish_bedroom(ctx: BuildContext, x: int, y: int, z: int):
    """Place a bed, nightstand, and chest in a small room."""
    ctx.place(x + 1, y, z + 1, "red_bed", facing="south", part="head")
    ctx.place(x + 1, y, z + 2, "red_bed", facing="south", part="foot")
    ctx.place(x + 3, y, z + 1, "oak_planks")
    ctx.place(x + 3, y + 1, z + 1, "lantern")
    ctx.place(x, y, z + 3, "chest", facing="south")


def furnish_kitchen(ctx: BuildContext, x: int, y: int, z: int, width: int):
    """Place a kitchen counter with furnaces and crafting table."""
    for i in range(width):
        ctx.place(x + i, y, z, "smooth_stone_slab", type="bottom")
    ctx.place(x, y, z, "furnace", facing="south")
    ctx.place(x + width - 1, y, z, "crafting_table")
    ctx.place(x + 1, y, z, "cauldron")


def furnish_office(ctx: BuildContext, x: int, y: int, z: int, desks: int = 4):
    """Place desks and chairs in an office floor."""
    for i in range(desks):
        row = i // 2
        col = i % 2
        dx = x + col * 5
        dz = z + row * 4
        ctx.place(dx, y, dz, "oak_fence")
        ctx.place(dx + 1, y, dz, "oak_fence")
        ctx.place(dx, y + 1, dz, "oak_slab", type="bottom")
        ctx.place(dx + 1, y + 1, dz, "oak_slab", type="bottom")
        ctx.place(dx, y, dz + 1, "oak_stairs", facing="north")


def furnish_lobby(ctx: BuildContext, x: int, y: int, z: int, width: int, length: int):
    """Furnish a skyscraper lobby with reception desk, seating, and plants."""
    mid_x = x + width // 2
    for i in range(-2, 3):
        ctx.place(mid_x + i, y, z + 2, "polished_andesite_slab", type="bottom")
        ctx.place(mid_x + i, y, z + 3, "smooth_stone")
    ctx.place(x + 2, y, z + length - 3, "oak_stairs", facing="east")
    ctx.place(x + 3, y, z + length - 3, "oak_stairs", facing="west")
    ctx.place(x + width - 4, y, z + length - 3, "oak_stairs", facing="east")
    ctx.place(x + width - 3, y, z + length - 3, "oak_stairs", facing="west")
    ctx.place(x + 1, y, z + 1, "potted_oak_sapling")
    ctx.place(x + width - 2, y, z + 1, "potted_oak_sapling")
    for i in range(1, width - 1, 2):
        for j in range(1, length - 1, 2):
            ctx.place(x + i, y, z + j, "white_concrete")


def furnish_lounge(ctx: BuildContext, x: int, y: int, z: int, width: int, length: int):
    """Furnish a rooftop lounge with bar, seating, and lighting."""
    for i in range(min(5, width - 2)):
        ctx.place(x + 1 + i, y, z + 1, "dark_oak_slab", type="bottom")
        ctx.place(x + 1 + i, y, z + 2, "dark_oak_planks")
    for i in range(0, min(5, width - 2), 2):
        ctx.place(x + 1 + i, y, z + 3, "oak_stairs", facing="north")
    ctx.place(x + 1, y, z + length - 2, "spruce_stairs", facing="east")
    ctx.place(x + width - 2, y, z + length - 2, "spruce_stairs", facing="west")
    ctx.place(x + width // 2, y + 3, z + length // 2, "lantern", hanging="true")
