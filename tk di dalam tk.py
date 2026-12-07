from tkinter import*
def buka_window_kedua():
    window2 = Toplevel(root)
    window2.title("Window kedua")
    window2.geometry("250x150")
    label2 = Label(window2,text="this second window")
    label2.pack(pady=20)
root =Tk()
root.title("Window Utama")
root.geometry("300x200")
btn = Button(root,text="Buka Window kedua",command=buka_window_kedua)
btn.pack(pady=50)
root.mainloop()