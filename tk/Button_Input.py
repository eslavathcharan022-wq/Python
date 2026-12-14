from tkinter import *

mwindow = Tk()

#method after clicking button.
def clicked():
    label = Label(mwindow,text='I love Myself.',font=('Calibri',30)) # there is no height attribute it takes only height of the font.
    label.pack(pady=10)

#creating user input.
user_input = Entry(mwindow,width=20,font=('Arial',20))  # Entry class is used to create a text field.
user_input.pack(padx=20,pady=10)

#creating button.
my_button = Button(mwindow,text='click',padx=20,pady=10,font=('Algerian',20),command=clicked) # command is used to call the method.
my_button.pack(padx=40,pady=25)

mwindow.mainloop()