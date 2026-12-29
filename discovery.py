from pathlib import Path


def discover_themes(theme_folder: Path):
    avaible_themes = []
    for item in theme_folder.rglob("*"):
        if item.is_dir() and item.parent == theme_folder:
            avaible_themes.append(item.stem)
    return avaible_themes


def discover_profiles(profile_folder: Path):
    avaible_profiles = []
    for item in profile_folder.rglob("*.lua"):
        if (
            item.is_file()
            and item.parent == profile_folder
            and item.stem != "current-profile"
        ):
            avaible_profiles.append(item.stem)
    return avaible_profiles


def get_config_elements(config_folder: Path):
    config_elements = []
    for item in config_folder.rglob("*"):
        if item.is_file():
            config_elements.append(item)
    return config_elements
