import asyncio
import logging

import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.registries.image_registry import image_registry
from raylib_game_jam.registries.audio_registry import audio_registry
from raylib_game_jam.grid.tile_grid import TileGrid
from raylib_game_jam.ui.menus.totem_menu import totem_menu

logger = logging.getLogger(__name__)


def initialise_resources():
    game_manager.debug = True
    game_manager.setup_logging(log_level=logging.DEBUG)

    image_registry.load_resources()
    audio_registry.load_resources()


async def execute_game():
    tile_grid = TileGrid(
        pyray.Rectangle(0.0, 0.0, game_manager.width, game_manager.height),
    )
    menu = totem_menu()

    while not pyray.window_should_close():
        audio_registry.update()
        menu.process_inputs()

        async with game_manager.render(pyray.BLACK):
            tile_grid.render()
            menu.render()


def tear_down_resources():
    image_registry.tear_down()
    audio_registry.tear_down()


if __name__ == "__main__":
    with game_manager.window("Dominion", 720, 720):
        initialise_resources()
        try:
            asyncio.run(execute_game())
        finally:
            tear_down_resources()
