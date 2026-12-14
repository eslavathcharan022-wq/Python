from tkinter import *

mw = Tk()

mw.title('Frames')
mw.geometry('700x700')

frame1 = LabelFrame(mw,text="Frame1",width=200, padx=10,pady=10)
frame1.grid(row=0,column=1,padx=20,pady=10)

# btn = Button(frame1,text='quit',padx=60,pady=20,font=('Arial',14),command=mw.quit)
# btn.pack()

def box_ver(num_v):
    box_lb.config(pady=num_v)

def box_hor(num_h):
    box_lb.config(padx=num_h)

ver = Scale(frame1,from_=0,to=100,command=box_ver)
ver.grid(row=0,column=0,pady=(0,20))

hor = Scale(frame1,from_=0,to=100,orient=HORIZONTAL,command=box_hor)
hor.grid(row=0,column=1,pady=(0,20))

frame2 = LabelFrame(mw,text='frame 2',width=300,padx=10,pady=10,font=('',14))
frame2.grid(row=0,column=5,padx=20,pady=10)

box_lb = Label(frame2,text='Box',bg='blue')
box_lb.pack(pady=20)

mw.mainloop()