from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk 

root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x400')

upload = Image.open("/Users /yochan /Desktop /Python Coding /Tkinter Widgets /money.jpg ")
upload = upload.resize((300, 300))
image = ImageTk.photoImage(upload)
Label = Label(root,image=image, bg='light blue')
Label.place(x=100, y=20)

label=Label(root,
    text="Hey user. Welcome to our Denomination counter Application.",
    bg='light blue')
label1.place(relx=0.5, y=140, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
        "Alert", "Do you want to calulate the Denomination count?")
    if MsgBox == 'ok':
        topwin()

button1 = Button(root,
                 text="lets Get started",
                 command=msg,
                 bg='brown',
                 fg='white')
button.place(x=250, y=160)

def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg='light grey')
    top.geometry('600x350+50+50')

    label = label(top, text='Entertotal amount', bg='light grey')
    entry = Entry(top)
    lbl = Label(top, text="Here are number notes for each denomination", bg='light grey')

    L1 = label(top, text="2000",bg='light grey')
    L2 = label(top, text="500",bg='light grey')
    L3 = label(top, text="100",bg='light grey')

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculator():
        try:
            global amount
            amount = int(entry.get())
            note2000 = amount // 2000
            amount %= 2000
            note500 = amount //500
            amount %= 500
            note100 = amount //100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Error", "please enter a valid number. ")

    btn = Button(top, text='Calculate', command=calculator, bg='brown', fg='wite')
    
    label.place(x=230, y=50)
    entry.place(x=200, y=50)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

root.mainloop()

