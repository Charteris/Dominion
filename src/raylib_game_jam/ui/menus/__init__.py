import logging
from typing import Optional

import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.ui.elements import Element
from raylib_game_jam.ui.theme import Theme
from raylib_game_jam.utils.image import Image

logger = logging.getLogger(__name__)


class Menu:
    def __init__(
        self,
        title: str,
        position: pyray.Vector2,
        texture_name: str,
    ):
        self.title = title
        self.image = Image(position, texture_name)

        self.elements: list[Element] = []
        self.title_position = pyray.Vector2(
            self.image.render_box.x,
            self.image.bounds.y + self.image.bounds.height * 0.1,
        )

    def process_inputs(self):
        for element in self.elements:
            element.process_inputs()

    def render(self):
        self.image.render()

        if self.title != "":
            Theme.render_font_centered(self.title, self.title_position)

        for element in self.elements:
            element.render()
