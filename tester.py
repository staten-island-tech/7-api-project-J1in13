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

def getcat():
    response = requests.get("https://cataas.com/cat?json=true")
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
catask = input("Would you like to get a random cat? Type anything if yes, type EXACTLY 'no' if not. ")
if catask != "no" and tt123 == "test":
    data = getcat()
    catid = data["id"]

if tt123 != "test":
    if catask != "no":
        print()
        print(getcat())
        print()
    catid = input("input a cat id ")

display_image_from_url(f"https://cataas.com/cat/{catid}")















