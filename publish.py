"""Publish the GTK theme under a fresh name so running apps reload it."""

import subprocess
import uuid
from typing import Any


def publish(theme_dict: Any) -> None:
    themes = theme_dict.HOME_DIR / ".themes"
    # GTK 3 caches a theme's CSS by name for the life of each app, so setting
    # the same name again changes nothing. A new alias forces a fresh load.
    name = f"FlatColor-pimp-{uuid.uuid4().hex[:8]}"
    (themes / name).symlink_to("FlatColor", target_is_directory=True)
    subprocess.run(
        ["gsettings", "set", "org.gnome.desktop.interface", "gtk-theme", name],
        check=True,
    )
    # Running apps keep the CSS they parsed, so the old aliases can go.
    for old in themes.glob("FlatColor-pimp-*"):
        if old.name != name and old.is_symlink():
            old.unlink()
