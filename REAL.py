import requests

import tkinter as tk



# window = tk.Tk()
# window.title("Image Example")
# window.geometry("400x400")

# tk.PhotoImage(file="cat.png")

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
        "mimetype": data["mimetype"],
    }
randcat = getcat()
print(randcat)
catid = input("input a cat id")
print(f"https://cataas.com/cat/{catid}")





  









