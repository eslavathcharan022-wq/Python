from tkinter import *

mw = Tk()

mw.title('Frames')
mw.geometry('500x500')

frame1 = LabelFrame(mw,text="Frame1", padx=10,pady=10)
frame1.pack()

btn = Button(frame1,text='quit',padx=60,pady=20,font=('Arial',14),command=mw.quit)
btn.pack()

def rv_res():
    rv_lb.config(text=rv.get())


rv = StringVar()
rv.set('java')
Radiobutton(frame1, text='op1',value='java',variable=rv,font=('Arial',14),command=rv_res).pack(pady=(20,10))
Radiobutton(frame1, text='op2',value='python',variable=rv,font=('Arial',14),command=rv_res).pack(pady=(0,10))
Radiobutton(frame1, text='op3',value='ruby',variable=rv,font=('Arial',14),command=rv_res).pack(pady=(0,10))

rv_lb = Label(frame1,text=rv.get(),font=('Arial',14))
rv_lb.pack()
mw.mainloop()