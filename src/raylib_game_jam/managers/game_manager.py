import asyncio
import logging
import colorlog
from contextlib import asynccontextmanager, contextmanager

import pyray

logger = logging.getLogger(__name__)


class GameManager:
    debug = False

    def __init__(self):
        self.width, self.height = 0, 0

    @property
    def screen_rect(self) -> pyray.Rectangle:
        return pyray.Rectangle(0, 0, self.width, self.height)

    @contextmanager
    def window(self, title: str, width: int, height: int, *, framerate: int = 60):
        self.width = width
        self.height = height
        pyray.init_window(width, height, title)
        pyray.set_target_fps(framerate)
        yield
        pyray.close_window()

    @asynccontextmanager
    async def render(self, background_color: pyray.Color = pyray.GRAY):
        pyray.begin_drawing()
        pyray.clear_background(background_color)
        yield
        if self.debug:
            pyray.draw_fps(self.width - 100, 10)
        pyray.end_drawing()
        await asyncio.sleep(0)

    def setup_logging(
        self, *, log_level: int = logging.INFO, pyray_log_level: int = pyray.LOG_ERROR
    ) -> logging.Logger:
        handler = colorlog.StreamHandler()
        handler.setFormatter(
            colorlog.ColoredFormatter(
                "%(light_black)s[%(asctime)s] %(blue)s%(name)s:%(log_color)s%(levelname)s:%(reset)s %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
                log_colors={
                    "DEBUG": "cyan",
                    "INFO": "green",
                    "WARNING": "yellow",
                    "ERROR": "red",
                    "CRITICAL": "bold_red",
                },
            )
        )

        logger = logging.getLogger()
        logger.addHandler(handler)
        logger.setLevel(log_level)
        pyray.set_trace_log_level(pyray_log_level)
        return logger


game_manager = GameManager()
