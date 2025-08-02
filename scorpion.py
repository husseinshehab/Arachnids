import os
import argparse
from pathlib import Path
from PIL import Image
from PIL.ExifTags import TAGS
from datetime import datetime

def display_metadata(file_path):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        print(f"❌ File not found: {file_path}")
        return

    print(f"\n📂 File: {path.name}")
    print(f"📏 Size: {path.stat().st_size} bytes")
    print(f"📅 Created: {datetime.fromtimestamp(path.stat().st_ctime)}")

    try:
        with Image.open(path) as img:
            print(f"🖼️ Format: {img.format}")
            print(f"📐 Dimensions: {img.size[0]} x {img.size[1]}")

            exif_data = img._getexif() #Exchangeable Image File Format
            if exif_data:
                print("\n📸 EXIF Metadata:")
				# TAGS you see in the code is a dictionary or mapping that links numeric EXIF tag IDs
				#for exmple
				#TAGS = {
				#     36867: "DateTimeOriginal",  # The date and time the photo was taken
				#     272: "Make",                # Camera make (brand)
				#     305: "Model",               # Camera model
				#     282: "XResolution",         # Horizontal resolution in DPI
				#     283: "YResolution",         # Vertical resolution in DPI
				#     330: "ExposureTime",        # Exposure time (shutter speed)
				# }
                for tag_id, value in exif_data.items():
                    tag = TAGS.get(tag_id, tag_id)
                    print(f"   {tag}: {value}")
            else:
                print("⚠️ No EXIF metadata found.")
    except Exception as e:
        print(f"❌ Could not open {file_path} as an image: {e}")

def main():
    parser = argparse.ArgumentParser(description="Scorpion - Image metadata reader")
	"files"
	# This is a positional argument, meaning the user must provide it (no -- or - prefix).
	# nargs="+"
	# Means “one or more” values are expected
    parser.add_argument("files", nargs="+", help="Image files to process")
    args = parser.parse_args()

    for file in args.files:
        display_metadata(file)

if __name__ == "__main__":
    main()
