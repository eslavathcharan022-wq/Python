from tkinter import *
main_window = Tk()  #it creates a object main_window from the class TK

label = Label(main_window,text="charan naik",font=('Arial,20'),padx=30,pady=30) #font and pad is optional attribute.
label.pack(side=BOTTOM) #side is optional attribute.  pack is used to show/place the label in the window
main_window.mainloop()   #mainloop() is used to show the window, without mainloop() it will not shown.