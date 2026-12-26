from pathlib import Path

current_directory = Path.cwd()
config_folder = Path.home() / ".config" / "hypr"
profile_folder = config_folder / "profiles"
config_elements = []
for item in config_folder.rglob("*"):
    if item.is_file():
        config_elements.append(item)

user_profile_choice = ""
choices = ["1", "2", "3"]
default_profile = 'return "full"'
profile = ""
profile_file = ""

print("What profile you want to use it?")
user_profile_choice = input()


if user_profile_choice not in choices:
    print("It's not a valid choice")
    print("Setting profile to default")
    user_profile_choice = default_profile
    print(user_profile_choice)
elif user_profile_choice == choices[0]:
    user_profile_choice = 'return "full"'
elif user_profile_choice == choices[1]:
    user_profile_choice = 'return "balanced"'
elif user_profile_choice == choices[2]:
    user_profile_choice = 'return "performance"'

for item in config_elements:
    if "current-profile" in item.name:
        profile_file = item
        profile_file.write_text(user_profile_choice, encoding="utf-8")
        profile = item.read_text(encoding="utf-8")
        print(item.read_text(encoding="utf-8"))
