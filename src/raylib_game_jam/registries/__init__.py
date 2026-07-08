import logging
from pathlib import Path
from typing import ClassVar

logger = logging.getLogger(__name__)


class Registry[T]:
    resource_path: ClassVar[Path] = Path(__file__).resolve().parents[3] / "res"

    def __str__(self) -> str:
        return f"DEFAULT REGISTRY STRING NOT OVERRIDDEN"

    @property
    def resource_name(self) -> str:
        return "resource"

    @property
    def default_resource_path(self) -> Path:
        return self.resource_path

    @property
    def resource_types(self) -> list[str]:
        return []

    def load_resources(self, *, resource_path: Path | None = None) -> list[Path]:
        if resource_path is None:
            resource_path = self.default_resource_path

        if not self.resource_types:
            raise RuntimeError("Registry.resource_type was not overridden")

        resources = []
        for resource_type in self.resource_types:
            resources.extend(resource_path.glob(f"**/*{resource_type}"))

        logger.info("Loading %i %ss...", len(resources), self.resource_name)
        for path in resources:
            self.load_resource(self.resource_path / path)
        logger.info(self)

    def load_resource(self, path: Path) -> T:
        raise RuntimeError("Registry.load_resource was not overridden")
