from pathlib import Path
from PIL import Image,UnidentifiedImageError

path = Path("img/task2")

for file in path.iterdir():
    if file.is_file() and file.suffix.lower() in {".jpg", ".png"}:
        try:
            image = Image.open(file)
        except UnidentifiedImageError:
            print("Это не изображение")
            continue

        image.show()

        print(f"Информация об изображении({file.name}):")
        print(f"Размер: {image.width} px X {image.height} px")
        print(f"Формат: {image.format}")
        print(f"Цветовая модель: {image.mode}\n")