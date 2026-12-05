from tkinter import *

root = Tk()
root.geometry("800x800")
root.title("Colour Paint")
root.configure(bg="grey")

pensize = 1
pencolour = "black"
old_x = None
old_y = None


def setpensize():
    global pensize
    pensize = s1.get()


def setpencolour():
    global pencolour
    selectedindex = l1.curselection()

    if selectedindex:
        pencolour = l1.get(selectedindex[0])


def paint(event):
    global old_x, old_y

    setpencolour()
    setpensize()

    if old_x is not None and old_y is not None:
        c1.create_line(
            old_x, old_y, event.x, event.y,
            width=pensize,
            fill=pencolour,
            capstyle=ROUND,
            smooth=TRUE,
            splinesteps=36
        )

    old_x = event.x
    old_y = event.y


def brush():
    global pensize
    pensize = 10
    s1.set(10)


def pen():
    global pensize
    pensize = 1
    s1.set(1)


def eraser():
    global pencolour
    pencolour = "white"
    l1.selection_clear(0, END)


def reset():
    global old_x, old_y
    old_x = None
    old_y = None


c1 = Canvas(width=800, height=600, bg="white")
c1.place(x=0, y=200)


b1 = Button(
    root, text="Brush", width=10, height=5,
    font=("Arial", 14), command=brush)
b1.place(x=0, y=0)


b2 = Button(
    root, text="Pen", width=10, height=5,
    font=("Arial", 14), command=pen)
b2.place(x=150, y=0)


b3 = Button(
    root, text="Eraser", width=10, height=5,
    font=("Arial", 14), command=eraser)
b3.place(x=300, y=0)


colours = ["red", "orange", "yellow", "green",
           "blue", "purple", "pink"]

l1 = Listbox(width=10, height=8)
l1.place(x=450, y=10)

for i in colours:
    l1.insert(END, i)


s1 = Scale(
    from_=1, to=100,
    orient=HORIZONTAL,
    length=200)
s1.place(x=550, y=50)

s1.set(1)

c1.bind('<B1-Motion>', paint)
c1.bind('<ButtonRelease-1>', reset)

root.mainloop()
