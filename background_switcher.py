import os
import subprocess
import time
from dataclasses import dataclass


@dataclass
class Image:
    name: str
    path: str

    @property
    def full_path(self) -> str:
        return self.path + self.name


def set_background_image(image: Image) -> None:
    # subprocess.run(["notify-send", "Set Background", image.full_path])
    os.system(f"feh --bg-scale {image.full_path}")


def main() -> None:
    folder: str = "/home/gandori/Downloads/gifs/frieren-dark/"

    files: list[str] = []
    try:
        files = os.listdir(folder)
    except Exception as e:
        subprocess.run(["notify-send", "test", str(e)])

    sorted_files: list[str] = list()

    file_names: list[str] = list()
    for file in files:
        file = file.replace("frame-", "").replace(".png", "")
        file_names.append(file)

    for file_name in sorted(file_names, key=int):
        for file in files:
            _file = file.replace("frame-", "").replace(".png", "")
            if file_name == _file:
                sorted_files.append(file)

    images: list[Image] = [Image(name=file, path=folder) for file in sorted_files]

    while True:
        for image in images:
            set_background_image(image)
            time.sleep(0.025)


if __name__ == "__main__":
    main()
