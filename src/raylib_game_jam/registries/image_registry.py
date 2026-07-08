import logging
from pathlib import Path
from typing import override

import pyray

from raylib_game_jam.registries import Registry

logger = logging.getLogger(__name__)


class ImageRegistry(Registry):
    images: dict[str, pyray.Texture] = {}

    def __str__(self) -> str:
        return f"Images: {list(self.images.keys())}"

    @property
    def resource_name(self) -> str:
        return "image"

    @property
    def default_resource_path(self) -> Path:
        return self.resource_path / "images"

    @property
    def resource_types(self) -> list[str]:
        return [".png", ".jpg", ".jpeg"]

    @override
    def load_resource(self, path: Path) -> pyray.Texture:
        logger.debug("Loading %s", path.as_posix())
        image_name = path.stem
        if image_name in self.images:
            logger.warning("Overriding image %s with %s", image_name, path.as_posix())

        self.images[image_name] = pyray.load_texture(str(path))
        if self.images[image_name].id == 0:
            logger.error("Texture %s did not load properly", image_name)
        return self.images[image_name]

    def tear_down(self):
        logger.info("Unloading images")
        for image in self.images.values():
            pyray.unload_texture(image)


image_registry = ImageRegistry()
