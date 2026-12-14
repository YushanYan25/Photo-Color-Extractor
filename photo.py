import tkinter as tk
from PIL import Image, ImageTk, ImageOps
import numpy as np
import sys

# get an array of avg colors for image
def get_color_list(imageFile):
    color_list = []
    for y in range(100):
        for x in range(80):
            rgb_value1 = imageFile.getpixel((10*x, 10*y))
            #rgb_value2 = imageFile.getpixel((10*x-1, 10*y))
            #rgb_value3 = imageFile.getpixel((10*x+1, 10*y))
            #rgb_value4 = imageFile.getpixel((10*x, 10*y-1))
            #rgb_value5 = imageFile.getpixel((10*x, 10*y+1))
            #rgb_red = np.average([np.array(rgb_value1)[0], np.array(rgb_value2)[0], np.array(rgb_value3)[0], np.array(rgb_value4)[0], np.array(rgb_value5)[0]])
            #rgb_blue = np.average([np.array(rgb_value1)[1], np.array(rgb_value2)[1], np.array(rgb_value3)[1], np.array(rgb_value4)[1], np.array(rgb_value5)[1]])
            #rgb_green = np.average([np.array(rgb_value1)[2], np.array(rgb_value2)[2], np.array(rgb_value3)[1], np.array(rgb_value4)[1], np.array(rgb_value5)[1]])
            #rgb_tup = (int(np.floor(rgb_red).item()), int(np.floor(rgb_blue).item()), int(np.floor(rgb_green).item()))
            color_list.append(rgb_value1)
    return color_list

# resize input images to stanford size
def image_resize(imageFile):
    width = 800
    height = 1000
    image = Image.open(imageFile)
    image = ImageOps.exif_transpose(image)
    im2 = image.resize((width,height), Image.Resampling.NEAREST)
    return im2

    
def main():
    root = tk.Tk()
    img = image_resize(sys.argv[1])
    #tk_img = ImageTk.PhotoImage(img)
    #label = tk.Label(root, image=tk_img)
    #label.image = tk_img  
    #label.pack()
    color_list = get_color_list(img)
    canvas = tk.Canvas(root, width=800, height=1000)
    canvas.pack()
    for y in range(100):
           for x in range(80):
               color = color_list[x + 80 * y]
               colorval = "#%02x%02x%02x" % (color)
               rec = canvas.create_rectangle(10*x, 10*y, 10*x + 9, 10*y + 9, fill=colorval, outline = colorval)
    root.mainloop()
    
if __name__ == "__main__":
    main()