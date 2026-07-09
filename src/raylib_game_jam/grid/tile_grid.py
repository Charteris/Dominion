import logging
from typing import Optional
import numpy as np
import vnoise

import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.registries.image_registry import image_registry
from raylib_game_jam.ui.theme import Theme

logger = logging.getLogger(__name__)


class TileGrid:
    TILE_HORIZONTAL_OFFSET = 52 * Theme.SCALE  # pixels
    TILE_VERTICAL_OFFSET = 11 * Theme.SCALE  # pixels
    TILE_DEPTH = 8 * Theme.SCALE
    TERRAIN_LAYERS = 3

    PLAINS_TEXTURE_NAME = "plains"
    SELECTION_TEXTURE_NAME = "selected_cell"

    def __init__(
        self, grid: pyray.Rectangle, tile_texture: Optional[pyray.Texture] = None
    ):
        self.grid = grid
        self.selected_cell_index: Optional[pyray.Rectangle] = None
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
        self.tile_size = pyray.Vector2(self.tile_bounds.width, self.tile_bounds.height)

        self.tiles_per_row = int(self.grid.width // self.TILE_HORIZONTAL_OFFSET + 1)
        self.tiles_per_column = int(self.grid.height // self.TILE_VERTICAL_OFFSET + 1)
        self.noise = self.generate_perlin_noise()
        self.tiles = [
            self.compute_tile_position(x, y)
            for y in range(self.tiles_per_column)
            for x in range(self.tiles_per_row)
        ]

    def generate_perlin_noise(
        self,
        *,
        scale: float = 50.0,
        octaves: int = 6,
        persistence: float = 0.5,
        lacunarity: float = 2.0,
    ) -> list[float]:
        vn = vnoise.Noise()
        grid = np.zeros((self.tiles_per_row, self.tiles_per_column))
        for i in range(self.tiles_per_row):
            for j in range(self.tiles_per_column):
                grid[i][j] = vn.noise2(
                    i / scale,
                    j / scale,
                    octaves=octaves,
                    persistence=persistence,
                    lacunarity=lacunarity,
                    repeat_x=self.tiles_per_row,
                    repeat_y=self.tiles_per_column,
                )

        # Normalize the grid to the range [0, 1]
        grid_min = np.min(grid)
        grid_max = np.max(grid)
        normalized_grid = (grid - grid_min) / (grid_max - grid_min)
        return normalized_grid.ravel().tolist()

    def highlight_cell(self):
        mouse_position = pyray.get_mouse_position()
        if not pyray.check_collision_point_rec(
            mouse_position, game_manager.screen_rect
        ):
            self.selected_cell_index = None
            return

        x_index = (mouse_position.x - self.grid.x) // self.TILE_HORIZONTAL_OFFSET + 1
        y_index = (mouse_position.y - self.grid.y) // self.TILE_VERTICAL_OFFSET + 1
        index = self.get_1d_index(x_index, y_index)
        if index >= len(self.tiles) or index < 0:
            # logger.warning(
            #     "Whatcha do wrong buddy? index=%i; num_tiles=%i", index, len(self.tiles)
            # )
            self.selected_cell_index = None
            return
        self.selected_cell_index = index

    def compute_tile_position(self, x_index: int, y_index: int) -> pyray.Rectangle:
        position = pyray.Rectangle(
            (self.grid.x + x_index) * self.TILE_HORIZONTAL_OFFSET,
            (self.grid.y + y_index) * self.TILE_VERTICAL_OFFSET,
            self.tile_texture.width * Theme.SCALE,
            self.tile_texture.height * Theme.SCALE,
        )
        if y_index % 2 == 1:
            position.x += self.TILE_HORIZONTAL_OFFSET * 0.5

        index = self.get_1d_index(x_index, y_index)
        if index >= 0 and index < len(self.noise):
            layer = round(self.noise[index] * (self.TERRAIN_LAYERS - 1))
            position.y += self.TILE_DEPTH * layer
        else:
            logger.warning(
                "Whatcha do wrong buddy? index=%i; num_tiles=%i", index, len(self.noise)
            )
        return position

    def get_1d_index(self, x_index: int, y_index: int) -> int:
        return int(y_index * self.tiles_per_row + x_index)

    def render_tile(
        self,
        texture: Optional[pyray.Texture],
        bounds: pyray.Rectangle,
        *,
        tint: pyray.Color = pyray.WHITE,
    ):
        if texture is None:
            logger.warning("Texture should not be None!")
            pyray.draw_rectangle_lines_ex(bounds, 1, tint)
        else:
            pyray.draw_texture_pro(
                texture, self.tile_bounds, bounds, self.tile_size, 0.0, tint
            )

    def render(self):
        self.highlight_cell()
        for index, tile in enumerate(self.tiles):
            self.render_tile(self.tile_texture, tile)
            if self.selected_cell_index == index:
                self.render_tile(self.selection_texture, tile)
