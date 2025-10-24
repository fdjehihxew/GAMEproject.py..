from customtkinter import *
from random import randint

win = CTk()
win.geometry('400x300')
win.title("Соціальне опитування")

def show_win():
    win2 = CTk()
    win2.geometry('200x100')
    win2.title('Мої вітання')
    Label2 = CTkLabel(win2, text='Дуже дякуємо')
    Label2.pack(pady=20)
    win2.mainloop()

def show_no():
    x_random = randint(0,250)
    y_random = randint(0,250)
    but_no.place(x=x_random, y=y_random)
Label = CTkLabel(win, text="Чи подобається тобі Логіка?")
Label.pack(pady=40)

but_yes = CTkButton(win, text='Так', command=show_win)
but_yes.place(x=50,y=200)

but_no = CTkButton(win, text='Ні', command=show_no )
but_no.place(x=200,y=200)


win.mainloop()