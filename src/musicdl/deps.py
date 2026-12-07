"""Detection des dependances optionnelles, evaluee au lancement."""

from __future__ import annotations

import importlib.util
import shutil
from dataclasses import dataclass

from musicdl.config import is_termux


@dataclass(frozen=True)
class Dependency:
    label: str
    module: str | None = None      # dependance Python
    binary: str | None = None      # outil systeme
    hint: str = ""                 # affiche si absent

    @property
    def available(self) -> bool:
        if self.module and importlib.util.find_spec(self.module) is None:
            return False
        if self.binary and shutil.which(self.binary) is None:
            return False
        return True


YOUTUBE = Dependency("YouTube / YouTube Music", module="yt_dlp")
_SPOTIFY_TERMUX_HINT = (
    "Spotify n'est pas pris en charge sur Android/Termux : spotdl depend de "
    "pydantic-core, qui n'a pas de version Android et ne compile pas sur le "
    "telephone.\n"
    "Alternative : cherche le titre ou l'album sur YouTube Music et colle le "
    "lien music.youtube.com dans l'option YouTube (bonnes metadonnees, "
    "rangement Artiste/Album)."
)

SPOTIFY = Dependency(
    "Spotify",
    module="spotdl",
    hint=_SPOTIFY_TERMUX_HINT
    if is_termux()
    else 'installer avec : pip install "musicdl[spotify]" (ou uv sync --extra spotify)',
)
SOUNDCLOUD = Dependency("SoundCloud", module="scdl")

FFMPEG = Dependency(
    "ffmpeg",
    binary="ffmpeg",
    hint="requis pour la conversion audio - pkg install ffmpeg / apt install ffmpeg / winget install Gyan.FFmpeg",
)


def js_runtime_ok() -> bool:
    """deno OU node suffit pour yt-dlp anti-bot."""
    return shutil.which("deno") is not None or shutil.which("node") is not None


def js_runtime_hint() -> str:
    return (
        "aucun runtime JS trouve (deno ou node) - "
        "requis par yt-dlp pour l'anti-bot YouTube. "
        "PC: installer deno. Termux: pkg install nodejs."
    )
