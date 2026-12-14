from tkinter import *

mw = Tk()

mw.iconbitmap('img/icon.ico')
mw.title('hello')
def say_hello():
    name = user.get()
    greeting = "hello "+name+" !"
    if name != '':
        label.config(text = greeting)
        user.delete(0,END)
    else:
        label.config(text='enter your name?')

#creating a text field.
user = Entry(mw,font=('Arial',14))
user.pack(padx=20,pady=5)

#creating the label.
label = Label(mw,text='enter your name?',font=('Calibri',20),padx=15,pady=10)
label.pack(pady=5)

#creating a button.
button = Button(mw,text='click',font=('Arial',10),padx=20,pady=15,command=say_hello)
button.pack(pady=10)
mw.mainloop()