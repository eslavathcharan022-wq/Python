from tkinter import *

mw = Tk()

mw.title('Frames')
mw.geometry('500x500')

frame1 = LabelFrame(mw,text="Frame1", padx=10,pady=10)
frame1.pack()

btn = Button(frame1,text='quit',padx=60,pady=20,font=('Arial',14),command=mw.quit)
btn.pack()

months = ['januaray','febraury','march','april','may','june','july','august','september','october','november','december']
selected = StringVar()
selected.set('january')
# opt = OptionMenu(frame1,selected,'charan','gopi','jyothi','revathi')
opt = OptionMenu(frame1,selected,*months)
opt.config(font=('Algerian',18))
opt.pack()

opt_menu = frame1.nametowidget(opt.menuname)
opt_menu.config(font=('Algerian',12))

mw.mainloop()