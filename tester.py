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




def getcat(id):
    response = requests.get(id)
    if response.status_code != 200:
        print("Error fetching data!")
        return None
    data = response.json()
    #return data
    return {
        "id": data["id"],
        "tags": data["tags"],
        "created_at": data["created_at"],
        "url": data["url"],
        "mimetype": data["mimetype"],
    }


tt123 = "test"
catask = input("Would you like to get a random cat? Type anything if yes, type EXACTLY 'no' if not. ")
if catask != "no":
    data = getcat("https://cataas.com/cat?json=true")
    catid = data["id"]
    print(data)
    window = tkinter.Tk()
    window.title("Cat Info") # title at the top of the window
    window.geometry("400x250") # set the size (width x height)
    window.resizable(False, False) # keep it from being resized
    # --- Widgets (the things that go inside the window) ---
    # Label: tells user what to do
    prompt = tkinter.Label(window, text=f"id: {data["id"]}",
    font=("Arial", 14))
    prompt.pack(pady=10) # pack() places the widget; pady adds space above and below`

if catask == "no":
    catid = input("input a cat id: ")
    print(getcat(f"https://cataas.com/cat/{catid}?json=true"))

display_image_from_url(f"https://cataas.com/cat/{catid}")


















