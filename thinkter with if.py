from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Form Hobi (place)")
root.geometry("420x240")
root.resizable(False, False)

def tampilkan():
    pilihan = []

    if var_game.get(): pilihan.append("Main Game")
    if var_music.get(): pilihan.append("Dengar Musik")
    if var_sport.get(): pilihan.append("Olahraga")
    if var_design.get(): pilihan.append("Desain")

    if pilihan:
        messagebox.showinfo("Pilihan Makanan", "Anda memilih:\n" + ", ".join(pilihan))
    else:
        messagebox.showinfo("error")



Label(root, text="Pilih Hobi Kamu", font=("Arial", 14, "bold")).place(x=20, y=15)
Label(root, text="Centang beberapa opsi di bawah ini:").place(x=20, y=45)

# variabel checkbox
var_game = IntVar()
var_music = IntVar()
var_sport = IntVar()
var_design = IntVar()

# checkbutton (pakai place)
Checkbutton(root, text="Main Game", variable=var_game).place(x=20, y=75)
Checkbutton(root, text="Dengar Musik", variable=var_music).place(x=20, y=100)
Checkbutton(root, text="Olahraga", variable=var_sport).place(x=20, y=125)
Checkbutton(root, text="Desain", variable=var_design).place(x=20, y=150)

# output label


Button(root, text="Tampilkan", width=12, command=tampilkan).place(x=280, y=80)

root.mainloop()