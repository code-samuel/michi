from discovery import (
    discover_themes,
    discover_profiles,
    get_config_elements,
    get_current_profile,
    get_current_theme,
)
from manager import validate_profile, validate_theme
from pathlib import Path

config_folder = Path.home() / ".config" / "hypr"
profile_folder = config_folder / "profiles"
theme_folder = config_folder / "themes"
default_profile = "full"
default_theme = "default"
avaible_themes = discover_themes(theme_folder)
avaible_profiles = discover_profiles(profile_folder)
config_elements = get_config_elements(config_folder)
theme_file = ""
user_profile_choice = ""
user_theme_choice = ""

print("What theme do you want to use it?")
user_theme_choice = input()
print("What profile do you want to use it?")
user_profile_choice = input()

profile = validate_profile(
    user_profile_choice, default_profile, profile_folder, avaible_profiles
)
theme = validate_theme(user_theme_choice, default_theme, avaible_themes)


current_profile_file, current_profile = get_current_profile(config_elements)
current_profile_file.write_text(f'return "{profile}"', encoding="utf-8")

current_theme_file, current_theme = get_current_theme(config_elements)
current_theme_file.write_text(f'return "{theme}"', encoding="utf-8")
