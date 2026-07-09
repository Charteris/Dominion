import pyray

from raylib_game_jam.managers.game_manager import game_manager
from raylib_game_jam.registries.image_registry import image_registry
from raylib_game_jam.ui.elements.totem_button import TotemButton
from raylib_game_jam.ui.menus import Menu
from raylib_game_jam.ui.theme import Theme


def totem_menu() -> Menu:
    temp_position = pyray.Vector2(game_manager.width * 0.9, game_manager.height * 0.5)
    menu = Menu("Totems", temp_position, "totem_panel")

    button_texture = image_registry.images["eagle_totem_button"]
    button_size = pyray.Vector2(
        button_texture.width * Theme.SCALE, button_texture.height * Theme.SCALE
    )
    temp_position.y = menu.title_position.y + Theme.FONT_SIZE * 3.5

    for totem_name, totem_texture_name, totem_cost in [
        ("Eagle", "eagle_totem_button", 100),
        ("Baboon", "baboon_totem_button", 100),
        ("Gorilla", "gorilla_totem_button", 100),
        ("Owl", "owl_totem_button", 100),
    ]:
        menu.elements.append(
            TotemButton(temp_position, totem_name, totem_texture_name, totem_cost)
        )
        temp_position.y += Theme.FONT_SIZE * 2.5 + button_size.y
    return menu
