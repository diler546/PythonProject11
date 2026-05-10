from pathlib import Path
from PIL import Image, ImageFilter, UnidentifiedImageError

path = Path("img/task1/old")
new_path = Path("img/task1/new")
new_path.mkdir(exist_ok=True)


for file in path.iterdir():
    if file.is_file() and file.suffix.lower() in {".jpg",".png"}:
        try:
            image = Image.open(file)
            filtered = image.filter(ImageFilter.CONTOUR)
            filtered.save(new_path / file.name)
        except UnidentifiedImageError:
            print("Это не изображение")
