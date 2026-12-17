from photo import image_resize, get_color_list
from db import save_image, get_color, get_id, init_db
import sys 
from PIL import Image

def main():
    path = sys.argv[1]
    img = image_resize(sys.argv[1])
    color_list = get_color_list(img)
    width = img.width
    height = img.height
    init_db()
    save_image(path, width, height, color_list)
    id = get_id(path)
    print(get_color(id[0], 55, 1))
    print(img.getpixel((10, 550)))

if __name__ == "__main__":
    main()