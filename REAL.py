import requests
import tkinter
from PIL import Image, ImageTk
import urllib.request
import io
def display_image_from_url(url, data1, data2, data3, data4, data5):
    root = tkinter.Tk()
    root.title("Cat image")
    window = tkinter.Tk()
    window.title("Cat info")
    try:
        with urllib.request.urlopen(url) as u:
            raw_data = u.read()
        image = Image.open(io.BytesIO(raw_data))
        photo_imageobj = ImageTk.PhotoImage(image)

        label = tkinter.Label(root, image=photo_imageobj)
        label.pack()
        
        idtext = tkinter.Label(window, text=f"{data1}",
        font=("Arial", 14))
        idtext.pack(pady=10) 
        tagtext = tkinter.Label(window, text=f"{data2}",
        font=("Arial", 14))
        tagtext.pack(pady=10) 
        created_at_info = tkinter.Label(window, text=f"{data3}",
        font=("Arial", 14))
        created_at_info.pack(pady=10) 
        urltext = tkinter.Label(window, text=f"{data4}",
        font=("Arial", 14))
        urltext.pack(pady=10) 
        kinda_unnecessary_text = tkinter.Label(window, text=f"{data5}",
        font=("Arial", 14))
        kinda_unnecessary_text.pack(pady=10) 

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
    print(data)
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
if catask != "no":
    data = getcat("https://cataas.com/cat?json=true")
    catid = data["id"]

if catask == "no":
    catid = input("input a cat id: ")
    data = getcat(f"https://cataas.com/cat/{catid}?json=true")

display_image_from_url(f"https://cataas.com/cat/{catid}", f"id : {data["id"]}", f"tags : {data["tags"]}", f"created at : {data["created_at"]}", f"url : {data["url"]}", f"mimetype : {data["mimetype"]}")








  









