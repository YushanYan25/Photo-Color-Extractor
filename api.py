from fastapi import FastAPI, HTTPException, UploadFile
import db 
import photo 

app = FastAPI()
db.init_db()

@app.get("/images/{image_id}/squares")
def retrieve_image(image_id: int):
    image = db.get_image(image_id) #call get_image on whatever is in db - squares.db
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    squares = db.load_squares(image_id)
    return {
        "name": image[0],
        "width": image[1],
        "height":image[2], 
        "squares": squares
    }

@app.get("/images")
def retrieve_all_images():
    image_list = db.load_images()
    return_list = []
    for image in image_list:
        return_list.append({"filename": image[0], "width": image[1], "height":image[2]})
    return {
        "all_images": return_list
    }

@app.post("/images/{images_id}")
def upload_pic(file: UploadFile):
    try:
        image = photo.image_resize(file.file) #remember to only open an image with PIL once (opened with resize function)
    except:
        raise HTTPException(status_code = 400, detail="Unidentified image format") #if the Image.open could not execute within resize, this exception would have been raised
    if image.width > 10000 or image.height > 10000:
        raise HTTPException(status_code = 413, detail="Image uploaded was too large")
    color_list = photo.get_color_list(image)
    filename = file.filename
    image_id = db.save_image(filename, image.width, image.height, color_list)
    return{
        "image_id": image_id
    }

@app.delete("/images/{image_id}", status_code=204) #status code set here because w/o error this is what the function should always return as the status code, 204 is standard for server processed request but has nothing to return
def delete_image(image_id: int):
    image = db.get_image(image_id)
    if image is None: 
        raise HTTPException(status_code=404, detail="Image not found")
    db.delete_image(image_id)

@app.get("/images/{image_id}") #? marks end of path, row and col are query parameters
def get_color_pix(image_id: int, row: int, col: int):
    image = db.get_image(image_id) 
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    color_pix = db.get_color(image_id, row, col)
    return{
        "color_tup": color_pix, 
        "red": color_pix[0], 
        "green":color_pix[1],
        "blue":color_pix[2]
    }