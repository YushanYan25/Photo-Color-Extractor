import sqlite3 
import numpy as np

#create connection 
#connection = sqlite3.connect("squares.db")

#create cursor
#cursor = connection.cursor()

def init_db():
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    cursor.execute("DROP TABLE images")
    cursor.execute("DROP TABLE squares")
    cursor.execute("CREATE TABLE IF NOT EXISTS images(id INTEGER PRIMARY KEY AUTOINCREMENT, filename TEXT, width INT, height INT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS squares (image_id, row, col, red, green, blue)")
    connection.close()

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

def get_id(filename):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    id = cursor.execute("SELECT id FROM images WHERE (filename = ?)", [filename]).fetchone()
    connection.close()
    return id 

def get_color(id, row, col):
    connection = sqlite3.connect("squares.db")
    cursor = connection.cursor()
    tup = cursor.execute("SELECT red, green, blue FROM squares WHERE (image_id = ?) AND (row = ?) AND (col = ?)", (id, row, col)).fetchone()
    connection.close()
    return tup

#Close connection
#connection.close()