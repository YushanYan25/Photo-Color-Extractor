import tkinter as tk
from PIL import Image, ImageOps
import numpy as np
import sys

#Code with numpy
 #rgb_value2 = imageFile.getpixel((10*x-1, 10*y))
 #rgb_value3 = imageFile.getpixel((10*x+1, 10*y))
 #rgb_value4 = imageFile.getpixel((10*x, 10*y-1))
 #rgb_value5 = imageFile.getpixel((10*x, 10*y+1))
 #rgb_red = np.average([np.array(rgb_value1)[0], np.array(rgb_value2)[0], np.array(rgb_value3)[0], np.array(rgb_value4)[0], np.array(rgb_value5)[0]])
 #rgb_blue = np.average([np.array(rgb_value1)[1], np.array(rgb_value2)[1], np.array(rgb_value3)[1], np.array(rgb_value4)[1], np.array(rgb_value5)[1]])
 #rgb_green = np.average([np.array(rgb_value1)[2], np.array(rgb_value2)[2], np.array(rgb_value3)[1], np.array(rgb_value4)[1], np.array(rgb_value5)[1]])
 #rgb_tup = (int(np.floor(rgb_red).item()), int(np.floor(rgb_blue).item()), int(np.floor(rgb_green).item()))


# get an array of avg colors for image
def get_color_list(imageFile):
    color_list = []
    height_range = int(np.floor(imageFile.height / 10).item())
    width_range = int(np.floor(imageFile.width / 10).item())
    for y in range(height_range):
        for x in range(width_range):
            rgb_value1 = imageFile.getpixel((10*x, 10*y))
            tup = (x, y, rgb_value1[0], rgb_value1[1], rgb_value1[2])
            color_list.append(tup)
    return color_list

# resize input images to stanford size
def image_resize(imageFile):
    imageFile = Image.open(imageFile)
    imageFile = ImageOps.exif_transpose(imageFile)
    width = int(np.floor(imageFile.width / 5).item())
    height = int(np.floor(imageFile.height / 5).item())
    finImage = imageFile.resize((width,height), Image.Resampling.NEAREST)
    return finImage
    
def main():
    root = tk.Tk()
    img = image_resize(sys.argv[1])
    color_list = get_color_list(img)
    print(color_list)
    # canvas = tk.Canvas(root, width=img.width, height=img.height)
    # canvas.pack()
    # height_range = int(np.floor(img.height / 10).item())
    # width_range = int(np.floor(img.width / 10).item())
    # for y in range(height_range):
    #         for x in range(width_range):
    #            color = color_list[x + width_range * y]
    #            colorval = "#%02x%02x%02x" % (color)
    #            rec = canvas.create_rectangle(10*x, 10*y, 10*x + 9, 10*y + 9, fill=colorval, outline = colorval)
    # root.mainloop()
    
if __name__ == "__main__":
    main()