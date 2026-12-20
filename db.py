import sqlite3 
import numpy as np

#create connection 
#connection = sqlite3.connect("squares.db")

#create cursor
#cursor = connection.cursor()

def init_db():
    connection = sqlite3.connect("squares.db") #open connection
    cursor = connection.cursor()               #create cursor exeucute all sql commands 
    cursor.execute("CREATE TABLE IF NOT EXISTS images(id INTEGER PRIMARY KEY AUTOINCREMENT, filename TEXT, width INT, height INT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS squares (image_id, row, col, red, green, blue)")
    connection.close()  #close connection

#Insert image files into table
def save_image(filename, width, height, color_list):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    cursor.execute("INSERT INTO images(filename, width, height) VALUES(?, ?, ?)", (filename, width, height))
    image_id = cursor.lastrowid
    for i in range(len(color_list)):
        cursor.execute("INSERT INTO squares(image_id, row, col, red, green, blue) VALUES(?, ?, ?, ?, ?, ?)", (image_id, color_list[i][1], color_list[i][0], color_list[i][2],color_list[i][3], color_list[i][4]))
    connection.commit()
    connection.close()
    return image_id

#Get image info from image_id
def get_image(image_id):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    image = cursor.execute("SELECT filename, width, height FROM images WHERE (id = ?)", [image_id]).fetchone()
    connection.close()
    return image 

#Return list of tups with info about all stored images 
def load_images():
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    images = cursor.execute("SELECT filename, width, height FROM images").fetchall()
    connection.close()
    return images

#Return list of tups with position/color info for all squares in one stored image 
def load_squares(image_id):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    color_list = cursor.execute("SELECT row, col, red, green, blue FROM squares WHERE (image_id = ?) ORDER BY row, col", [image_id]).fetchall()
    connection.close()
    return color_list

#Return tup of colors for a specific image id and row and col positions 
def get_color(id, row, col):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    tup = cursor.execute("SELECT red, green, blue FROM squares WHERE (image_id = ?) AND (row = ?) AND (col = ?)", (id, row, col)).fetchone()
    connection.close()
    return tup

#Deletes all rows in images and squares tables associated with image_id
def delete_image(image_id):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM images WHERE (id = ?)", [image_id])
    cursor.execute("DELETE FROM squares WHERE (image_id = ?)", [image_id])
    connection.commit() #any inserts and deletes need connection.commit
    connection.close()