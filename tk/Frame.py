from tkinter import *

mw = Tk()

mw.title('Frames')
mw.geometry('500x500')

frame1 = LabelFrame(mw,text="Frame1", padx=10,pady=10)
frame1.pack()

btn = Button(frame1,text='quit',padx=60,pady=20,font=('Arial',14),command=mw.quit)
btn.pack()

mw.mainloop()