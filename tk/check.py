from tkinter import *

mw = Tk()

mw.title('Frames')
mw.geometry('500x500')

frame1 = LabelFrame(mw,text="Frame1", padx=10,pady=10)
frame1.pack()

btn = Button(frame1,text='quit',padx=60,pady=20,font=('Arial',14),command=mw.quit)
btn.pack()

def cv_res():
    cv_lb.config(text=cv.get())

cv = StringVar()
cb1 = Checkbutton(frame1,text='Do you want parcel?',variable=cv,font=('Arial',14),onvalue='Yes',offvalue='No',command=cv_res)
cb1.deselect()
cb1.pack(pady=20)

cv1 = StringVar()
cb2 = Checkbutton(frame1,text='Do you want to eat?',variable=cv1,font=('Arial',14),onvalue='Yes',offvalue='No',command=cv_res)
cb2.deselect()
cb2.pack(pady=10)

cv_lb = Label(frame1,text=cv.get(),font=('Arial',14))
cv_lb.pack()
mw.mainloop()