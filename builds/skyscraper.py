"""Modern glass-and-concrete skyscraper with furnished interiors.

Layout (top-down, 20x20 footprint):
    ┌──────────────┐
    │  GLASS TOWER │  20 floors
    │              │  Each floor: 4 blocks tall
    │              │
    └──────────────┘
    ┌──────────────────┐
    │   ENTRANCE CANOPY│  Wider base (24x24)
    └──────────────────┘

Interior floors:
  - Ground: Lobby with reception, seating, plants
  - Floors 1-17: Offices with desks and chairs
  - Floor 18: Executive suite
  - Floor 19 (roof): Rooftop lounge with bar
"""

from gdpc import Editor, Block
from pyglm.glm import ivec3

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from framework import (
    BuildContext, SKYSCRAPER_PALETTE,
    place_door, place_windows, place_torch_line,
    furnish_office, furnish_lobby, furnish_lounge,
    furnish_bedroom,
)

# ─── Config ──────────────────────────────────────────────────────────
WIDTH = 20
LENGTH = 20
FLOORS = 20
FLOOR_H = 4
CANOPY_EXTRA = 2


def build_skyscraper(editor: Editor, origin: ivec3):
    p = SKYSCRAPER_PALETTE
    ctx = BuildContext(editor, origin, p)

    total_h = FLOORS * FLOOR_H

    # ── Entrance canopy (ground level) ───────────────────────────────
    ctx.fill(-CANOPY_EXTRA, FLOOR_H, -CANOPY_EXTRA,
             WIDTH + CANOPY_EXTRA, FLOOR_H, LENGTH + CANOPY_EXTRA, p.detail)
    for cx, cz in [(-1, -1), (-1, LENGTH + 1), (WIDTH + 1, -1), (WIDTH + 1, LENGTH + 1)]:
        ctx.fill(cx, 0, cz, cx, FLOOR_H, cz, p.detail)

    # ── Main tower ───────────────────────────────────────────────────
    for floor in range(FLOORS):
        fy = floor * FLOOR_H

        ctx.fill(0, fy, 0, WIDTH, fy, LENGTH, p.floor)

        for x in range(WIDTH + 1):
            for dy in range(1, FLOOR_H):
                is_frame = (x == 0 or x == WIDTH or dy == FLOOR_H - 1)
                block = p.wall if is_frame else p.window
                ctx.place(x, fy + dy, 0, block)
                ctx.place(x, fy + dy, LENGTH, block)

        for z in range(1, LENGTH):
            for dy in range(1, FLOOR_H):
                is_frame = (z == 0 or z == LENGTH or dy == FLOOR_H - 1)
                block = p.wall if is_frame else p.window
                ctx.place(0, fy + dy, z, block)
                ctx.place(WIDTH, fy + dy, z, block)

        if floor % 5 == 0 and floor > 0:
            ctx.fill(0, fy, 0, WIDTH, fy, 0, p.accent)
            ctx.fill(0, fy, LENGTH, WIDTH, fy, LENGTH, p.accent)
            ctx.fill(0, fy, 0, 0, fy, LENGTH, p.accent)
            ctx.fill(WIDTH, fy, 0, WIDTH, fy, LENGTH, p.accent)

    # ── Roof ─────────────────────────────────────────────────────────
    roof_y = FLOORS * FLOOR_H
    ctx.fill(0, roof_y, 0, WIDTH, roof_y, LENGTH, p.roof)

    pad_x, pad_z = WIDTH // 2 - 3, LENGTH // 2 - 3
    ctx.fill(pad_x, roof_y + 1, pad_z, pad_x + 6, roof_y + 1, pad_z + 6, "white_concrete")
    for i in range(7):
        ctx.place(pad_x + 1, roof_y + 1, pad_z + i, "yellow_concrete")
        ctx.place(pad_x + 5, roof_y + 1, pad_z + i, "yellow_concrete")
    for i in range(1, 6):
        ctx.place(pad_x + i, roof_y + 1, pad_z + 3, "yellow_concrete")

    for x in range(WIDTH + 1):
        ctx.place(x, roof_y + 1, 0, "iron_bars")
        ctx.place(x, roof_y + 1, LENGTH, "iron_bars")
    for z in range(1, LENGTH):
        ctx.place(0, roof_y + 1, z, "iron_bars")
        ctx.place(WIDTH, roof_y + 1, z, "iron_bars")

    # ── Entrance ─────────────────────────────────────────────────────
    door_x = WIDTH // 2
    ctx.fill(door_x - 1, 1, 0, door_x + 1, 3, 0, "air")
    place_door(ctx, door_x, 1, 0, "iron_door", facing="south")
    place_door(ctx, door_x + 1, 1, 0, "iron_door", facing="south")

    # ── Interior: Elevator core ──────────────────────────────────────
    ex, ez = WIDTH // 2 - 1, LENGTH // 2 - 1
    for floor in range(FLOORS):
        fy = floor * FLOOR_H
        ctx.hollow_box(ex, fy, ez, ex + 3, fy + FLOOR_H, ez + 3, "iron_block")
        ctx.fill(ex, fy + 1, ez, ex, fy + 2, ez, "air")
        for dy in range(1, FLOOR_H):
            ctx.place(ex + 2, fy + dy, ez + 2, "ladder", facing="south")

    # ── Interior: Lobby (ground floor) ───────────────────────────────
    furnish_lobby(ctx, 1, 1, 1, WIDTH - 2, LENGTH - 2)
    for lx in range(3, WIDTH - 2, 4):
        ctx.place(lx, FLOOR_H - 1, LENGTH // 2, "sea_lantern")

    # ── Interior: Office floors (1-17) ───────────────────────────────
    for floor in range(1, FLOORS - 2):
        fy = floor * FLOOR_H
        furnish_office(ctx, 2, fy + 1, 2, desks=4)
        furnish_office(ctx, WIDTH - 10, fy + 1, 2, desks=4)
        furnish_office(ctx, 2, fy + 1, LENGTH - 8, desks=4)
        furnish_office(ctx, WIDTH - 10, fy + 1, LENGTH - 8, desks=4)
        for lx in range(3, WIDTH - 2, 5):
            for lz in range(3, LENGTH - 2, 5):
                ctx.place(lx, fy + FLOOR_H - 1, lz, "sea_lantern")

    # ── Interior: Executive suite (floor 18) ─────────────────────────
    exec_y = (FLOORS - 2) * FLOOR_H
    for i in range(5):
        ctx.place(3 + i, exec_y + 1, 3, "dark_oak_slab", type="bottom")
        ctx.place(3 + i, exec_y, 3, "dark_oak_planks")
    ctx.place(5, exec_y + 1, 5, "oak_stairs", facing="north")

    for i in range(4):
        for dy in range(3):
            ctx.place(WIDTH - 2, exec_y + 1 + dy, 2 + i, "bookshelf")

    for i in range(4):
        ctx.place(3 + i, exec_y + 1, LENGTH - 4, "oak_slab", type="bottom")
        ctx.place(3 + i, exec_y, LENGTH - 4, "oak_fence")
    for i in range(4):
        side = "north" if i < 2 else "south"
        ctx.place(3 + i, exec_y + 1, LENGTH - 5 if i < 2 else LENGTH - 3, "oak_stairs", facing=side)

    # ── Interior: Rooftop lounge (floor 19) ──────────────────────────
    lounge_y = (FLOORS - 1) * FLOOR_H
    furnish_lounge(ctx, 1, lounge_y + 1, 1, WIDTH - 2, LENGTH - 2)


if __name__ == "__main__":
    editor = Editor(buffering=True)
    build_area = editor.getBuildArea()
    origin = ivec3(build_area.offset.x, 64, build_area.offset.z)
    build_skyscraper(editor, origin)
    print("Skyscraper built!")
