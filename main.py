from tkinter import *

window = Tk()
window.geometry("400x250")
window.title("Miles to Km Converter")

text_1 = Label(text="Miles")
text_1.grid(row=0, column=2)

text_2 = Label(text="Km")
text_2.grid(row=1, column=2)

text_3 = Label(text="is equal to")
text_3.grid(row=1, column=0)

miles = Entry()
miles.grid(row=0, column=1)

kilometers = Label()
kilometers.grid(row=1, column=1)


def convert():
    kilometers.config(text=1.60934*int(miles.get()))


button = Button(text="Calculate", command=convert)
button.grid(row=2, column=1)

window.mainloop()
