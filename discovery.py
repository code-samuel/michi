from pathlib import Path
import json


def discover_themes(theme_folder: Path):
    avaible_themes = []
    for item in theme_folder.rglob("*"):
        if item.is_dir() and item.parent == theme_folder:
            avaible_themes.append(item)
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


def get_current_profile(config_elements):
    profile_file = Path.home() / ".config" / "hypr" / "profiles" / "current-profile.lua"
    if profile_file.is_file():
        print("Current profile found at preferred path")
        current_profile = profile_file.read_text(encoding="utf-8")
        return profile_file, current_profile

    print("Current profile not found at preferred path. Using fallback.")
    for item in config_elements:
        if "current-profile" == item.stem:
            profile_file = item
    current_profile = profile_file.read_text(encoding="utf-8")
    return profile_file, current_profile


def get_current_theme(config_elements):
    theme_file = Path.home() / ".config" / "hypr" / "themes" / "current-theme.lua"
    if theme_file.is_file():
        print("Current theme found at preferred path")
        current_theme = theme_file.read_text(encoding="utf-8")
        return theme_file, current_theme

    print("Current theme not found at preferred path. Using fallback.")
    for item in config_elements:
        if "current-theme" == item.stem:
            theme_file = item
    current_theme = theme_file.read_text(encoding="utf-8")
    return theme_file, current_theme


def get_theme_elements(theme_folder):
    with (theme_folder / "metadata.json").open("r", encoding="utf-8") as file:
        theme_data = json.load(file)
        return theme_data
