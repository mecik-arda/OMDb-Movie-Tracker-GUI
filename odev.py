import tkinter as tk
from tkinter import messagebox, scrolledtext 
import http.client
import json
import sqlite3
import ssl 
import webbrowser
import requests 
from io import BytesIO
from googletrans import Translator 
from PIL import Image, ImageTk 

ssl._create_default_https_context = ssl._create_unverified_context

vt_conn = sqlite3.connect("movies.db")
vt_cursor = vt_conn.cursor()
vt_cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    year TEXT,
    imdb_score TEXT,
    summary TEXT
)
""")
vt_conn.commit()

translator = Translator()

root = tk.Tk()
root.title("Warning")

window_width = 400
window_height = 300
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_pos = (screen_width // 2) - (window_width // 2)
y_pos = (screen_height // 2) - (window_height // 2) - 100 

root.geometry(f"{window_width}x{window_height}+{x_pos}+{y_pos}")

label = tk.Label(
    root,
    text="Before starting the project, you need to download the libraries given below and get the site's API key.\n\n"
         "The project was tested on Python version 3.10.\n\n"
         "Due to the limited API I received from www.omdbapi.com,\n\n"
         "currently only data visible on the Terminal can be fetched :(\n\n"
         "Even if you don't write the full name of the movie you want to search, the closest name will be presented to you from the API.",
    padx=15, pady=15,
    wraplength=300, 
    justify="left"  
)
label.pack()

def devam_filmlerini_goster():
    film_ad = giris.get().strip()
    if not film_ad:
        messagebox.showwarning("Warning", "Please enter a movie name!")
        return

    try:
        api_conn = http.client.HTTPSConnection("www.omdbapi.com")
        api_conn.request("GET", f"/?t={film_ad}&apikey=a54d4575")
        res = api_conn.getresponse()
        veri = res.read()

        try:
            film_veri = json.loads(veri.decode("utf-8"))
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid data received from API. Please check your connection!")
            return

        if "Title" not in film_veri:
            messagebox.showerror("Error", "Movie not found. Please make sure you spelled it correctly!")
            return

        ana_film_baslik = film_veri["Title"]
        ana_film_yil = film_veri["Year"]

        api_conn.request("GET", f"/?s={ana_film_baslik.split()[0]}&apikey=a54d4575") 
        res = api_conn.getresponse()
        veri = res.read()

        try:
            film_serisi = json.loads(veri.decode("utf-8"))
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid data received from API. Please check your connection!")
            return

        if "Search" in film_serisi:
            devam_filmleri = [
                f"- {film['Title']} ({film['Year']})"
                for film in film_serisi['Search']
                if film['Title'] != ana_film_baslik and int(film['Year'][:4]) > int(ana_film_yil[:4])
            ]

            devam_filmleri_metni = "\n".join(devam_filmleri)

            if devam_filmleri:
                messagebox.showinfo("Sequels", "Sequels for {} series:\n\n{}".format(ana_film_baslik, devam_filmleri_metni))
            else:
                messagebox.showinfo("Sequels", f"No sequels found for the {ana_film_baslik} series!")

        else:
            messagebox.showerror("Error", "No franchise sequels found for this movie!")

    except Exception as e:
        messagebox.showerror("Connection Error", f"API connection failed, check your internet connection:\n{e}")

def open_second_window():
    second_window = tk.Toplevel(root)
    second_window.title("Required Libraries")

    window_width = 400
    window_height = 200
    x_pos = (screen_width // 2) - (window_width // 2)
    y_pos = (screen_height // 2) - (window_height // 2) + 100  

    second_window.geometry(f"{window_width}x{window_height}+{x_pos}+{y_pos}")

    entry1 = tk.Entry(second_window, width=50)
    entry1.insert(0, "pip install googletrans==4.0.0-rc1")
    entry1.pack(padx=20, pady=5)

    entry2 = tk.Entry(second_window, width=50)
    entry2.insert(0, "sudo apt-get install python3-tk")
    entry2.pack(padx=20, pady=5)

    entry3 = tk.Entry(second_window, width=50)
    entry3.insert(0, "pip install pillow")
    entry3.pack(padx=20, pady=5)

    entry4 = tk.Entry(second_window, width=50)
    entry4.insert(0, "pip install requests")
    entry4.pack(padx=20, pady=5)

    entry5 = tk.Entry(second_window, width=50)
    entry5.insert(0, "https://www.omdbapi.com/apikey.aspx")
    entry5.pack(padx=20, pady=5)

    tk.Button(second_window, text="Close", command=second_window.destroy).pack(pady=5)

root.after(500, open_second_window)

root.mainloop()

def cevir_metni(metin, src="en", dest="tr"):
    try:
        cevrilen = translator.translate(metin, src=src, dest=dest)
        return cevrilen.text
    except Exception as e:
        print("Translation error:", e)
        return metin  

def film_ara():
    global poster_label, poster_photo 
    film_ad = giris.get().strip()
    if not film_ad:
        messagebox.showwarning("Warning", "Please enter the name of the movie you want to learn about.")
        return

    try:
        api_conn = http.client.HTTPSConnection("www.omdbapi.com")
        api_conn.request("GET", f"/?t={film_ad}&apikey=a54d4575")
        res = api_conn.getresponse()
        veri = res.read()

        try:
            film_veri = json.loads(veri.decode("utf-8"))
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid data received from API. Please check your connection.")
            return

        sonuc_alan.delete("1.0", tk.END)

        if "Title" in film_veri:
            ozet_cevrilen = cevir_metni(film_veri['Plot'], src="en", dest="tr")

            film_bilgi = f"""⭐ Movie Name: {film_veri['Title']}
Year: {film_veri['Year']}
Runtime: {film_veri['Runtime']}
Genre: {film_veri['Genre']}
Director: {film_veri['Director']}
Writer: {film_veri['Writer']}
Actors: {film_veri['Actors']}
Language: {film_veri['Language']}
Country: {film_veri['Country']}
Awards: {film_veri['Awards']}
Summary (TR):  
{ozet_cevrilen}
"""
            sonuc_alan.insert(tk.END, film_bilgi)

            try:
                poster_url = film_veri.get("Poster", "")
                
                if not poster_url or poster_url == "N/A":
                    messagebox.showwarning("Warning", "No poster found for this movie.")
                    return

                response = requests.get(poster_url)
                response.raise_for_status()  

                image_data = BytesIO(response.content) 
                poster_image = Image.open(image_data)
                poster_image = poster_image.resize((200, 300)) 
                poster_photo = ImageTk.PhotoImage(poster_image)

                if 'poster_label' in globals() and poster_label is not None:
                    poster_label.destroy()

                poster_label = tk.Label(pencere, image=poster_photo)
                poster_label.image = poster_photo  
                poster_label.pack()

            except Exception as e:
                messagebox.showerror("Error", f"An error occurred while loading the poster:\n{e}")

            vt_kaydet(film_veri['Title'], film_veri['Year'], film_veri['imdbRating'], ozet_cevrilen)
            messagebox.showinfo("Information", "Movie details have been saved to the database!")
        else:
            messagebox.showerror("Error", "Movie not found. Please try a different name.")

    except Exception as e:
        messagebox.showerror("Connection Error", f"API connection failed, please ensure the movie name is correct:\n{e}")

def vt_kaydet(ad, yil, imdb_puan, ozet):
    vt_cursor.execute("INSERT INTO movies (name, year, imdb_score, summary) VALUES (?, ?, ?, ?)", 
                   (ad, yil, imdb_puan, ozet))
    vt_conn.commit()

def enter_ile_ara(event):
    film_ara()

pencere = tk.Tk()
pencere.title("Movie Search Application - Arda Meçik")
pencere.geometry("650x800")  
pencere.configure(bg="#1B2631")  

tk.Button(
    pencere, text="View Sequels", 
    command=devam_filmlerini_goster, 
    bg="#2980B9", fg="white", font=("Arial", 12, "bold")
).pack(pady=5)

frame = tk.Frame(pencere, bg="#5D6D7E", bd=5, relief="solid") 
frame.pack(fill="both", expand=True, padx=10, pady=10)

tk.Label(frame, text="Movie Name:", fg="#AED6F1", bg="#5D6D7E", font=("Arial", 14, "bold")).pack(pady=5)
giris = tk.Entry(frame, font=("Arial", 14), width=40)
giris.pack(pady=5)
giris.bind("<Return>", enter_ile_ara)  

tk.Button(
    frame, text="Search", 
    command=film_ara, 
    bg="#E74C3C", fg="white", font=("Arial", 12, "bold")
).pack(pady=5)

sonuc_alan = scrolledtext.ScrolledText(
    frame, height=18, width=65, wrap=tk.WORD, 
    font=("Arial", 12, "bold"), fg="white", bg="#34495E"
)
sonuc_alan.pack(pady=10)

pencere.mainloop()
vt_conn.close()