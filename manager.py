from pathlib import Path
import json


def validate_profile(
    user_profile_choice, default_profile, profile_folder, avaible_profiles
):
    if user_profile_choice not in avaible_profiles:
        print("It's not a valid profile choice")
        print("Setting profile to default")
        if default_profile in avaible_profiles:
            return default_profile
        else:
            create_default_profile(profile_folder, default_profile)
            return default_profile
    return user_profile_choice


def validate_theme(user_theme_choice, default_theme, avaible_themes):
    if user_theme_choice not in avaible_themes:
        print("It's not a valid theme choice")
        print("Setting theme to default")
        return default_theme
    return user_theme_choice


def apply_theme(theme_data: dict):
    for components in theme_data["components"]:
        print(components)


def create_default_profile(profile_folder, default_profile):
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
