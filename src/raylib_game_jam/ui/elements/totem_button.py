import logging
from typing import Callable

import pyray

from raylib_game_jam.ui.elements import Element
from raylib_game_jam.ui.theme import Theme
from raylib_game_jam.utils.image import Image

logger = logging.getLogger(__name__)


class TotemButton(Element):
    def __init__(
        self, position: pyray.Vector2, title: str, texture_name: str, cost: int
    ):
        self.on_click_callback = lambda: logger.debug("Button Clicked!")
        self.image = Image(position, texture_name)
        self.title = title
        self.cost = cost

        y_offset = self.image.size.y * 0.5 + Theme.FONT_SIZE * 0.5
        self.title_position = pyray.Vector2(position.x, position.y + y_offset)
        self.cost_position = pyray.Vector2(
            position.x, position.y + y_offset + Theme.FONT_SIZE
        )
        self.is_clicked = False

    def register_callback(self, callback: Callable[[], None]):
        self.on_click_callback = callback

    def process_inputs(self):
        mouse_position = pyray.get_mouse_position()
        if pyray.check_collision_point_rec(mouse_position, self.image.bounds):
            if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT):
                logger.debug("Mouse down")
                self.is_clicked = True

            elif pyray.is_mouse_button_released(pyray.MOUSE_BUTTON_LEFT):
                if self.is_clicked:
                    self.on_click_callback()
                logger.debug("Mouse released")
                self.is_clicked = False

    def render(self):
        self.image.render()
        Theme.render_font_centered(self.title, self.title_position)
        Theme.render_font_centered(str(self.cost), self.cost_position)
