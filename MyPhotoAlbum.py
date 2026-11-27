from tkinter import *
from tkinter import messagebox
from PIL import Image, Imagetk
window = Tk()
window.title("My Photo Album")
window.geometry("400x380")

title = Label(window, text='My Photo Album')
title.pack(pady=10)
img_file = Image.open('ing,jfif')
image_file = img_file.resize((300, 100))
photo = ImageTk.photoImage(img_file)
pic = Label(window, image=photo)
pic.pack(pady=5)

def show_message():
    messagebox.showinfo('Great', 'you click the photo')
msg_btn = Button(window, text='click to react', bg='blue', fg='white',  command=show_mmessage)
msg_btn.pack

def show_details():
    top = Toplevel()
    top.title('Photo details')
    top.geometry('200x120')
    info = Label(top, text= 'taken on: 1 june 2025')
    info.pack(pady=10)
    place = Label(top, text= 'location: My garden')
    place.pack()
    top.mainloop ()
details_btn = Button(window, text='see details', bg= 'green', fg= 'white', command=show_details)
details_btn.pack(pady=5)

window.mainloop()