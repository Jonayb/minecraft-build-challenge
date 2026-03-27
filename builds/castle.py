"""Medieval castle with towers, gatehouse, courtyard, and furnished interiors.

Layout (top-down, ~40x40):
    T---WALL---T
    |          |
    W  COURT   W    T = corner tower (7x7 cylinder)
    |   YARD   |    W = curtain wall
    |          |    G = gatehouse with arch
    T---G------T

Interior rooms:
  - Keep (center): Throne room (ground), bedchambers (upper)
  - Towers: spiral staircases
  - Gatehouse: arched entrance
  - Courtyard: well, kitchen hut
"""

from gdpc import Editor, Block
from pyglm.glm import ivec3

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from framework import (
    BuildContext, CASTLE_PALETTE,
    arch, crenellations, pitched_roof, spiral_staircase,
    place_door, place_torch_line, place_windows,
    furnish_throne_room, furnish_bedroom, furnish_kitchen,
)

# ─── Config ──────────────────────────────────────────────────────────
SIZE = 40            # overall footprint
WALL_H = 8          # curtain wall height
TOWER_H = 12        # tower height
TOWER_R = 3          # tower radius (diameter=7)
KEEP_W = 12          # keep width
KEEP_L = 12          # keep length
KEEP_H = 10          # keep wall height


def build_castle(editor: Editor, origin: ivec3):
    p = CASTLE_PALETTE
    ctx = BuildContext(editor, origin, p)

    # ── Foundation / ground ──────────────────────────────────────────
    ctx.fill(0, -1, 0, SIZE, -1, SIZE, p.floor)

    # ── Curtain walls ────────────────────────────────────────────────
    ctx.fill(0, 0, 0, SIZE, WALL_H, 0, p.wall)
    crenellations(ctx, 0, WALL_H + 1, 0, SIZE, p.accent, axis="x")

    ctx.fill(0, 0, SIZE, SIZE, WALL_H, SIZE, p.wall)
    crenellations(ctx, 0, WALL_H + 1, SIZE, SIZE, p.accent, axis="x")

    ctx.fill(0, 0, 0, 0, WALL_H, SIZE, p.wall)
    crenellations(ctx, 0, WALL_H + 1, 0, SIZE, p.accent, axis="z")

    ctx.fill(SIZE, 0, 0, SIZE, WALL_H, SIZE, p.wall)
    crenellations(ctx, SIZE, WALL_H + 1, 0, SIZE, p.accent, axis="z")

    # Wall-top walkway
    ctx.fill(1, WALL_H, 1, SIZE - 1, WALL_H, 2, p.floor)
    ctx.fill(1, WALL_H, SIZE - 2, SIZE - 1, WALL_H, SIZE - 1, p.floor)
    ctx.fill(1, WALL_H, 1, 2, WALL_H, SIZE - 1, p.floor)
    ctx.fill(SIZE - 2, WALL_H, 1, SIZE - 1, WALL_H, SIZE - 1, p.floor)

    # Torches on walls
    place_torch_line(ctx, 1, WALL_H + 1, 2, SIZE - 2, spacing=4, axis="x")
    place_torch_line(ctx, 2, WALL_H + 1, 1, SIZE - 2, spacing=4, axis="z")

    # ── Corner towers ────────────────────────────────────────────────
    tower_positions = [
        (0, 0), (SIZE - 6, 0), (0, SIZE - 6), (SIZE - 6, SIZE - 6)
    ]
    for tx, tz in tower_positions:
        ctx.cylinder(tx, 0, tz, tx + 6, TOWER_H, tz + 6, p.wall)
        ctx.fill(tx + 2, 0, tz + 2, tx + 4, TOWER_H - 1, tz + 4, "air")
        for layer in range(4):
            r = 3 - layer
            ctx.fill(tx + layer, TOWER_H + layer, tz + layer,
                     tx + 6 - layer, TOWER_H + layer, tz + 6 - layer, p.roof)
        crenellations(ctx, tx, TOWER_H + 1, tz, 7, p.accent, axis="x")
        crenellations(ctx, tx, TOWER_H + 1, tz + 6, 7, p.accent, axis="x")
        spiral_staircase(ctx, tx + 3, 0, tz + 3, TOWER_H, 1, "stone_brick_stairs")
        place_windows(ctx, tx + 3, 3, tz, 1, 1, p.window, axis="x")
        place_windows(ctx, tx + 3, 6, tz, 1, 1, p.window, axis="x")

    # ── Gatehouse (south wall, center) ───────────────────────────────
    gate_x = SIZE // 2 - 3
    gate_z = SIZE
    ctx.fill(gate_x, 0, gate_z, gate_x + 5, 5, gate_z, "air")
    arch(ctx, gate_x, 0, gate_z, width=6, height=6, block=p.detail, axis="z")
    for gx in [gate_x - 2, gate_x + 6]:
        ctx.fill(gx, 0, gate_z - 1, gx + 1, WALL_H + 3, gate_z + 1, p.wall)
        crenellations(ctx, gx, WALL_H + 4, gate_z - 1, 2, p.accent, axis="x")

    # ── Keep (center of courtyard) ───────────────────────────────────
    kx = SIZE // 2 - KEEP_W // 2
    kz = SIZE // 2 - KEEP_L // 2

    ctx.hollow_box(kx, 0, kz, kx + KEEP_W, KEEP_H, kz + KEEP_L, p.wall)
    ctx.fill(kx + 1, 0, kz + 1, kx + KEEP_W - 1, 0, kz + KEEP_L - 1, p.floor)
    ctx.fill(kx + 1, KEEP_H // 2, kz + 1, kx + KEEP_W - 1, KEEP_H // 2, kz + KEEP_L - 1, p.floor)
    pitched_roof(ctx, kx, KEEP_H, kz, KEEP_W, KEEP_L, p.roof, axis="x")
    place_door(ctx, kx + KEEP_W // 2, 1, kz, "oak_door", facing="south")
    place_windows(ctx, kx + 2, 2, kz, 3, 3, p.window, axis="x")
    place_windows(ctx, kx + 2, KEEP_H // 2 + 2, kz, 3, 3, p.window, axis="x")

    # ── Keep interiors ───────────────────────────────────────────────
    furnish_throne_room(ctx, kx + 1, 1, kz + 1, KEEP_W - 2, KEEP_L - 2)

    mid = kz + KEEP_L // 2
    ctx.fill(kx + 1, KEEP_H // 2 + 1, mid, kx + KEEP_W - 1, KEEP_H // 2 + 3, mid, p.wall)
    ctx.fill(kx + KEEP_W // 2, KEEP_H // 2 + 1, mid, kx + KEEP_W // 2, KEEP_H // 2 + 2, mid, "air")

    furnish_bedroom(ctx, kx + 1, KEEP_H // 2 + 1, kz + 1)
    furnish_bedroom(ctx, kx + 1, KEEP_H // 2 + 1, mid + 1)

    # ── Courtyard features ───────────────────────────────────────────
    well_x, well_z = SIZE // 2 + 8, SIZE // 2
    ctx.fill(well_x, 0, well_z, well_x + 2, 0, well_z + 2, "cobblestone")
    ctx.fill(well_x + 1, -3, well_z + 1, well_x + 1, 0, well_z + 1, "water")
    ctx.place(well_x, 0, well_z, "cobblestone_wall")
    ctx.place(well_x + 2, 0, well_z, "cobblestone_wall")
    ctx.place(well_x, 0, well_z + 2, "cobblestone_wall")
    ctx.place(well_x + 2, 0, well_z + 2, "cobblestone_wall")

    khx, khz = kx - 8, kz + 2
    ctx.hollow_box(khx, 0, khz, khx + 5, 4, khz + 5, "oak_planks")
    ctx.fill(khx + 1, 0, khz + 1, khx + 4, 0, khz + 4, p.floor)
    ctx.fill(khx + 1, 4, khz + 1, khx + 4, 4, khz + 4, "oak_planks")
    place_door(ctx, khx + 2, 1, khz, "oak_door", facing="south")
    furnish_kitchen(ctx, khx + 1, 1, khz + 1, 4)


if __name__ == "__main__":
    editor = Editor(buffering=True)
    build_area = editor.getBuildArea()
    origin = ivec3(build_area.offset.x, 64, build_area.offset.z)
    build_castle(editor, origin)
    print("Castle built!")
