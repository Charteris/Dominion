from enum import StrEnum, auto
import logging
from pathlib import Path
from typing import Union, override

import pyray

from raylib_game_jam.registries import Registry

logger = logging.getLogger(__name__)


class MusicUpdateEnum(StrEnum):
    RESUME = auto()
    PAUSE = auto()
    STOP = auto()


class AudioRegistry(Registry):
    sound_directory_name: str = "sounds"
    music_directory_name: str = "music"

    sound_effect: dict[str, pyray.Sound] = {}
    music: dict[str, pyray.Music] = {}

    def __init__(self):
        pyray.init_audio_device()
        self.active_music_streams: list[str] = []

    def __str__(self) -> str:
        return f"Audio samples: {list(self.sound_effect.keys())} | Music: {list(self.music.keys())}"

    @property
    def resource_name(self) -> str:
        return "audio sample"

    @property
    def default_resource_path(self) -> Path:
        return self.resource_path / "audio"

    @property
    def resource_types(self) -> list[str]:
        return [".wav", ".mp3"]

    def is_sound(self, path: Path) -> bool:
        return path.parent.stem == self.sound_directory_name

    def is_music(self, path: Path) -> bool:
        return path.parent.stem == self.music_directory_name

    def play_sound(self, sound_effect_name: str, *, volume: float | None = None):
        sound_effect = self.sound_effect.get(sound_effect_name)
        if sound_effect is None:
            raise RuntimeError(f"Audio sample '{sound_effect_name}' does not exist")

        if volume:
            pyray.set_sound_volume(sound_effect, volume)
        logger.debug("Playing sound %s", sound_effect_name)
        pyray.play_sound(sound_effect)

    def stream_music(self, music_name: str, *, volume: float | None = None):
        music_stream = self.music.get(music_name)
        if music_stream is None:
            raise RuntimeError(f"Music '{music_name}' does not exist")

        if volume:
            pyray.set_music_volume(music_stream, volume)
        logger.debug("Streaming music %s", music_name)
        pyray.play_music_stream(music_stream)
        self.active_music_streams.append(music_name)

    def update_active_music_stream(
        self, update_type: MusicUpdateEnum, **music_streams: str
    ):
        for stream_name in music_streams or self.active_music_streams:
            if stream_name not in self.active_music_streams:
                logger.warning(
                    "Cannot stop music %s as it is not currently active", stream_name
                )
                continue

            logger.debug(
                "Updating music stream %s to state %s", stream_name, update_type.value
            )
            match (update_type):
                case MusicUpdateEnum.RESUME:
                    pyray.resume_music_stream(self.music[stream_name])
                case MusicUpdateEnum.PAUSE:
                    pyray.pause_music_stream(self.music[stream_name])
                case MusicUpdateEnum.STOP:
                    pyray.stop_music_stream(self.music[stream_name])
                    self.active_music_streams.remove(stream_name)

    def update(self):
        if self.active_music_streams:
            for stream in self.active_music_streams:
                pyray.update_music_stream(self.music[stream])

    @override
    def load_resource(self, path: Path) -> Union[pyray.Sound, pyray.Music]:
        # TODO: Determine a method for loading music streams
        logger.debug("Loading %s", path.as_posix())
        audio_name = path.stem
        if audio_name in self.sound_effect:
            logger.warning("Overriding sound %s with %s", audio_name, path.as_posix())

        if self.is_sound(path):
            self.sound_effect[audio_name] = pyray.load_sound(str(path))
            return self.sound_effect[audio_name]

        elif self.is_music(path):
            self.music[audio_name] = pyray.load_music_stream(str(path))
            return self.music[audio_name]

        else:
            logger.warning(
                "Cannot determine audio type %s from parent %s. Generating as both sound and music stream.",
                path.as_posix(),
                path.parent,
            )
            self.sound_effect[audio_name] = pyray.load_sound(str(path))
            self.music[audio_name] = pyray.load_music_stream(str(path))
            return self.sound_effect[audio_name]

    def tear_down(self):
        logger.info("Unloading audio")
        for sound in self.sound_effect.values():
            pyray.unload_sound(sound)
        for music in self.music.values():
            pyray.unload_music_stream(music)
        pyray.close_audio_device()


audio_registry = AudioRegistry()
