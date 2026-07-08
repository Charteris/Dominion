import logging
from typing import Optional
import numpy as np

import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.registries.image_registry import image_registry

logger = logging.getLogger(__name__)


class TileGrid:
    # TODO: Don't be sloppy
    SCALE = 2
    TILE_HORIZONTAL_OFFSET = 52 * SCALE  # pixels
    TILE_VERTICAL_OFFSET = 11 * SCALE  # pixels

    PLAINS_TEXTURE_NAME = "plains"
    SELECTION_TEXTURE_NAME = "selected_cell"

    def __init__(
        self, grid: pyray.Rectangle, tile_texture: Optional[pyray.Texture] = None
    ):
        self.grid = grid
        self.selected_cell: Optional[pyray.Rectangle] = None
        self.selection_texture = image_registry.images.get(self.SELECTION_TEXTURE_NAME)

        self.tile_texture = tile_texture or image_registry.images.get(
            self.PLAINS_TEXTURE_NAME
        )
        if self.tile_texture is None:
            logger.error(
                "Failed to find default tile 'plains' - have you done something to the res folder?"
            )

        self.tile_bounds = pyray.Rectangle(
            0, 0, self.tile_texture.width, self.tile_texture.height
        )
        self.tile_half_size = pyray.Vector2(
            self.tile_bounds.width, self.tile_bounds.height
        )

        self.tiles_per_row = int(self.grid.width // self.TILE_HORIZONTAL_OFFSET + 1)
        self.tiles_per_column = int(self.grid.height // self.TILE_VERTICAL_OFFSET + 1)
        self.tiles = [
            self.compute_tile_position(x, y)
            for y in range(self.tiles_per_column)
            for x in range(self.tiles_per_row)
        ]

    def highlight_cell(self):
        mouse_position = pyray.get_mouse_position()
        if not pyray.check_collision_point_rec(
            mouse_position, game_manager.screen_rect
        ):
            self.selected_cell = None
            return

        x_index = (mouse_position.x - self.grid.x) // self.TILE_HORIZONTAL_OFFSET + 1
        y_index = (mouse_position.y - self.grid.y) // self.TILE_VERTICAL_OFFSET + 1
        index = int(y_index * self.tiles_per_row + x_index)
        if index >= len(self.tiles) or index < 0:
            logger.warning(
                "Whatcha do wrong buddy? index=%i; num_tiles=%i", index, len(self.tiles)
            )
            self.selected_cell = None
            return
        self.selected_cell = self.tiles[index]

    def compute_tile_position(self, x: int, y: int) -> pyray.Rectangle:
        position = pyray.Rectangle(
            (self.grid.x + x) * self.TILE_HORIZONTAL_OFFSET,
            (self.grid.y + y) * self.TILE_VERTICAL_OFFSET,
            self.tile_texture.width * self.SCALE,
            self.tile_texture.height * self.SCALE,
        )
        if y % 2 == 1:
            position.x += self.TILE_HORIZONTAL_OFFSET * 0.5
        # if y % 2 == 0:
        # position.y += 8
        return position

    def render(self):
        for tile in self.tiles:
            pyray.draw_texture_pro(
                self.tile_texture,
                self.tile_bounds,
                tile,
                self.tile_half_size,
                0.0,
                pyray.WHITE,
            )

        self.highlight_cell()
        if self.selected_cell is not None:
            pyray.draw_texture_pro(
                self.selection_texture,
                self.tile_bounds,
                self.selected_cell,
                self.tile_half_size,
                0.0,
                pyray.WHITE,
            )
