from tkinter import *

mw = Tk()

label1 = Label(mw,text='charan',font=('Arial',15),fg='blue')
label2 = Label(mw,text='gopi',font=('Arial',15),fg='grey')
label3 = Label(mw,text='jyothi',font=('Arial',15),fg='pink')
label4 = Label(mw,text='revathi',font=('Arial',15),fg='yellow')
label5 = Label(mw,text='chandu',font=('Arial',15),fg='green')
label6 = Label(mw,text='bicchi',font=('Arial',15),fg='orange')

button = Button(mw,text='click',bg = 'brown',fg='white', font=('Calibri',20))

label1.grid(row=0,column=0,padx=20,pady=20)
label2.grid(row=0,column=1,padx=20,pady=20)
label3.grid(row=0,column=2,padx=20,pady=20)
label4.grid(row=1,column=0,padx=20,pady=20)
label5.grid(row=1,column=1,padx=20,pady=20)
label6.grid(row=1,column=2,padx=20,pady=20)
button.grid(row=2,column=1,padx=20,pady=20)

mw.mainloop()