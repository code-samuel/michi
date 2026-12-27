from pathlib import Path

current_directory = Path.cwd()
config_folder = Path.home() / ".config" / "hypr"
profile_folder = config_folder / "profiles"
theme_folder = config_folder / "themes"
default_profile = "full"
default_theme = "default"
avaible_themes = []
avaible_profiles = []
profile = ""
profile_file = ""
theme = ""
theme_file = ""

config_elements = []
for item in config_folder.rglob("*"):
    if item.is_file():
        config_elements.append(item)
    if item.is_dir() and item.parent == theme_folder:
        avaible_themes.append(item.stem)
    if (
        item.is_file()
        and item.parent == profile_folder
        and item.stem != "current-profile"
    ):
        avaible_profiles.append(item.stem)

for item in avaible_themes:
    print(item)

for item in avaible_profiles:
    print(item)


user_profile_choice = ""
user_theme_choice = ""

print("What theme do you want to use it?")
user_theme_choice = input()
print("What profile do you want to use it?")
user_profile_choice = input()

if user_profile_choice not in avaible_profiles:
    print("It's not a valid profile choice")
    print("Setting profile to default")
    if default_profile in avaible_profiles:
        user_profile_choice = default_profile
    else:
        new_default_profile = profile_folder / f"{default_profile}.lua"
        new_default_profile.write_text(
            """
            hl.config({
                animations = { enabled = true },
                decoration = {
                    shadow = { enabled = true },
                    blur = { enabled = true },
                },
            })
            """,
            encoding="utf-8",
        )
        user_profile_choice = default_profile


if user_theme_choice not in avaible_themes:
    print("It's not a valid theme choice")
    print("Setting theme to default")
    user_theme_choice = default_theme

for item in config_elements:
    if "current-profile" in item.stem:
        profile_file = item
        profile_file.write_text(f'return "{user_profile_choice}"', encoding="utf-8")
        profile = item.read_text(encoding="utf-8")
        print(item.read_text(encoding="utf-8"))
    if "current-theme" in item.stem:
        theme_file = item
        theme_file.write_text(f'return "{user_theme_choice}"', encoding="utf-8")
        theme = item.read_text(encoding="utf-8")
