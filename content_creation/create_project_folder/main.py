import os
import argparse
from datetime import datetime
from dotenv import load_dotenv


def create_youtube_folders():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Content creation project structure CLI"
    )
    parser.add_argument("project_title", help="The name of the project")
    parser.add_argument(
        "-l",
        "--livestream",
        type=bool,
        default=False,
        help="If the project is a livestream or not",
    )

    args = parser.parse_args()

    base_path = os.getenv("CHANNEL_PATH")

    project_title = args.project_title.replace(" ", "_")
    is_stream = args.livestream

    # 2. Create Folder Name with Date (YYYY-MM-DD_Title)
    date_prefix = datetime.now().strftime("%Y-%m-%d")
    folder_name = f"{date_prefix}_{project_title}"
    project_path = os.path.join(base_path, folder_name)

    # 4. Define the Standard Structure
    folders = [
        "01_Footage/A-Roll",
        "01_Footage/B-Roll",
        "02_Audio/Music",
        "02_Audio/SFX",
        "03_Graphics_Assets",
        "04_Project_Files",
        "05_Exports/Drafts",
        "05_Exports/FINAL",
        "06_Marketing_Thumbnails",
    ]

    # 5. Add Stream-specific folders if needed
    if is_stream:
        folders.append("01_Footage/Raw_VOD")
        folders.append("01_Footage/Selects_Cuts")

    # 6. Create the Folders
    try:
        if not os.path.exists(project_path):
            os.makedirs(project_path)
            for folder in folders:
                os.makedirs(os.path.join(project_path, folder))
            print(f"\n✅ Success! Structure created at: {project_path}")
        else:
            print(f"\n❌ Error: Folder '{folder_name}' already exists.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    create_youtube_folders()
