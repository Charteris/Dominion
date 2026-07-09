import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.registries.image_registry import image_registry
from raylib_game_jam.ui.theme import Theme


class Image:
    def __init__(self, position: pyray.Vector2, texture_name: str):
        self.texture = image_registry.images[texture_name]

        self.size = pyray.Vector2(
            self.texture.width * Theme.SCALE, self.texture.height * Theme.SCALE
        )
        self.half_size = pyray.vector2_scale(self.size, 0.5)
        self.bounds = pyray.Rectangle(
            position.x - self.half_size.x,
            position.y - self.half_size.y,
            self.size.x,
            self.size.y,
        )

        self.texture_render_box = pyray.Rectangle(
            0, 0, self.texture.width, self.texture.height
        )
        self.render_box = pyray.Rectangle(
            position.x, position.y, self.size.x, self.size.y
        )

    def render(self, *, rotation: float = 0.0, tint: pyray.Color = pyray.WHITE):
        pyray.draw_texture_pro(
            self.texture,
            self.texture_render_box,
            self.render_box,
            self.half_size,
            rotation,
            tint,
        )

        if game_manager.debug:
            pyray.draw_rectangle_lines_ex(self.bounds, 1, pyray.WHITE)
