import requests
import tkinter
from PIL import Image, ImageTk
import urllib.request
import io
def display_image_from_url(url):
    root = tkinter.Tk()
    root.title("Cat image")
    try:
        with urllib.request.urlopen(url) as u:
            raw_data = u.read()
        image = Image.open(io.BytesIO(raw_data))
        photo_imageobj = ImageTk.PhotoImage(image)

        label = tkinter.Label(root, image=photo_imageobj)
        label.pack()
    except Exception as e:
        print(f"Image Error whoopsies (-_-;): {e}")
        error_label = tkinter.Label(root, text=f"Could not load image ({e})")
        error_label.pack()
    root.mainloop()

questionmark = ""
def getcat(id):
    response = requests.get(f"https://cataas.com/cat{id}?json=true")
    if response.status_code != 200:
        print("Error fetching data!")
        return None
    data = response.json()
    return data
    return {
        "id": data["id"],
        "tags": data["tags"],
        "created_at": data["created_at"],
        "url": data["url"],
        "mimetype": data["mimetype"],
    }

tt123 = "test"
choice = input("Type 'search' to search for a cat by id and 'random' to find a random cat. ")
if choice == "search":
    catid = input("Input a cat id: ")
    givencatid = getcat(f"/{catid}")
    print(givencatid)

if choice == "random":
    data = getcat(questionmark)
    catid = data["id"]
    print(data)



display_image_from_url(f"https://cataas.com/cat/{catid}")















