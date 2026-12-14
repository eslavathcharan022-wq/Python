from tkinter import *
from time import strftime

mw = Tk()

mw.title('Digital Clock')
mw.geometry('630x135')
mw.minsize(630,135)
mw.maxsize(630,135)

def clock_time():
    cur_time = strftime('%I:%M:%S %p')
    l1.config(text=cur_time)
    l1.after(1000,clock_time)


l1 = Label(mw,text='Digital Clock',font=('Arial',80),bg = 'black',fg='yellow',padx=10,pady=10)
l1.pack()

clock_time()
mw.mainloop()