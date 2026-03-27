from pyglm.glm import ivec3
from gdpc import Editor, Block
from gdpc.geometry import placeCuboid, placeCuboidHollow, placeFittingCylinder

from .palette import Palette


class BuildContext:
    """Origin-relative placement wrapper around GDPC Editor."""

    def __init__(self, editor: Editor, origin: ivec3, palette: Palette):
        self.editor = editor
        self.origin = origin
        self.palette = palette

    def world_pos(self, x: int, y: int, z: int) -> ivec3:
        """Convert local coordinates to world coordinates."""
        return self.origin + ivec3(x, y, z)

    def place(self, x: int, y: int, z: int, block: str, **props):
        """Place a single block at local coordinates."""
        self.editor.placeBlock(self.world_pos(x, y, z), Block(block, props) if props else Block(block))

    def fill(self, x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, block: str, **props):
        """Fill a cuboid region with a block type."""
        b = Block(block, props) if props else Block(block)
        placeCuboid(self.editor, self.world_pos(x1, y1, z1), self.world_pos(x2, y2, z2), b)

    def hollow_box(self, x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, block: str, **props):
        """Place a hollow cuboid (walls only, empty inside)."""
        b = Block(block, props) if props else Block(block)
        placeCuboidHollow(self.editor, self.world_pos(x1, y1, z1), self.world_pos(x2, y2, z2), b)

    def cylinder(self, x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, block: str, **props):
        """Place a cylinder fitting within the given bounding box."""
        b = Block(block, props) if props else Block(block)
        placeFittingCylinder(self.editor, self.world_pos(x1, y1, z1), self.world_pos(x2, y2, z2), b)
