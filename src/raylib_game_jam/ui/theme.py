from enum import StrEnum, auto

import pyray


class ColorType(StrEnum):
    Background = auto()
    Foreground = auto()
    Element = auto()
    ElementHover = auto()
    ElementPressed = auto()
    ElementDisable = auto()
    Border = auto()
    BorderHover = auto()
    BorderDisable = auto()
    Model = auto()
    Mesh = auto()
    Text = auto()
    TextHighlight = auto()


class Theme:
    SCALE: float = 2
    FONT_SIZE: int = 20
    PALETTE: dict[ColorType, pyray.Color] = {
        ColorType.Background: pyray.Color(),
        ColorType.Foreground: pyray.Color(),
        ColorType.Element: pyray.Color(),
        ColorType.ElementHover: pyray.Color(),
        ColorType.ElementPressed: pyray.Color(),
        ColorType.ElementDisable: pyray.Color(),
        ColorType.Border: pyray.Color(),
        ColorType.BorderHover: pyray.Color(),
        ColorType.BorderDisable: pyray.Color(),
        ColorType.Model: pyray.Color(),
        ColorType.Mesh: pyray.Color(),
        ColorType.Text: pyray.WHITE,
        ColorType.TextHighlight: pyray.Color(),
    }

    @staticmethod
    def render_font(text: str, position: pyray.Vector2):
        pyray.draw_text(
            text,
            int(position.x),
            int(position.y),
            Theme.FONT_SIZE,
            Theme.PALETTE[ColorType.Text],
        )

    @staticmethod
    def render_font_centered(text: str, position: pyray.Vector2):
        text_size = pyray.Vector2(
            pyray.measure_text(text, Theme.FONT_SIZE), Theme.FONT_SIZE
        )
        half_text_size = pyray.vector2_scale(text_size, 0.5)
        centered_position = pyray.vector2_subtract(position, half_text_size)
        Theme.render_font(text, centered_position)
