import os


def load_images(directory: str) -> dict:
    images = {}
    for character_name in os.scandir(directory):
        if character_name.is_dir():
            for image in os.scandir(character_name):
                if image.is_file():
                    images[image.path] = {
                        'name': character_name.name
                    }
    return images
