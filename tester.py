import requests
import tkinter as tk
from PIL import Image, ImageTk
import urllib.request
import io
def display_image_from_url(url):
    root = tk.Tk()
    root.title("Cat image")
    try:
        with urllib.request.urlopen(url) as u:
            raw_data = u.read()
        image = Image.open(io.BytesIO(raw_data))
        photo = ImageTk.PhotoImage(image)

        label = tk.Label(root, image=photo)
        label.pack()
    except Exception as e:
        print(f"Image Error (-_-;): {e}")
        error_label = tk.Label(root, text=f"Could not load image ({e})")
        error_label.pack()
    root.mainloop()

def getcat():
    response = requests.get("https://cataas.com/cat?json=true")
    if response.status_code != 200:
        print("Error fetching data!")
        return None
    data = response.json()
    return {
        "id": data["id"],
        "tags": data["tags"],
        "created_at": data["created_at"],
        "url": data["url"],
        #"mimetype": data["mimetype"],
    }
print(getcat())
catid = input("input a cat id: ")
while catid != "stop":
    image_url = f"https://cataas.com/cat/{catid}"
    display_image_from_url(image_url)
    catid = input("input a cat id: ")

#rlvjW7s7QChiFKF6















