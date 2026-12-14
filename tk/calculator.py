from tkinter import *

mw = Tk()

mw.title('calculator')
# mw.maxsize(300,300)
# mw.minsize(300,300)

firstNum = 0
math = ''
mathsign = ''
ms_list = ['+','-','*','/']

def clear():
    data.delete(0, END)

def calc(arith_type,ms):
    global firstNum,math,mathsign
    mathsign = ms
    math = arith_type
    firstNum = data.get()
    for x in ms_list:
        if x in firstNum:
            firstNum = firstNum.replace(x,'')
    clear()
    data.insert(0,firstNum + mathsign)

def equal():
    global firstNum,mathsign
    secondNum = data.get().replace(str(firstNum) + mathsign,'')
    clear()
    if math == 'add':
        result = int(firstNum) + int(secondNum)
    elif math == 'sub':
        result = int(firstNum) - int(secondNum)  
    elif math == 'mul':
        result = int(firstNum) * int(secondNum)
    elif math == 'div':
        result = int(firstNum) / int(secondNum)  
        result = round(result,3)
    data.insert(0,result)      
      
def btn_clicked(num):
    cur_num = data.get()
    clear()
    f_num = cur_num + num
    data.insert(0, f_num)

data = Entry(mw,width=14,font=('Arial',28),justify=RIGHT)

bt0 = Button(mw,text='0',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('0'))
bt1 = Button(mw,text='1',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('1'))
bt2 = Button(mw,text='2',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('2'))
bt3 = Button(mw,text='3',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('3'))
bt4 = Button(mw,text='4',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('4'))
bt5 = Button(mw,text='5',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('5'))
bt6 = Button(mw,text='6',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('6'))
bt7 = Button(mw,text='7',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('7'))
bt8 = Button(mw,text='8',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('8'))
bt9 = Button(mw,text='9',padx=36,pady=10,font=('Arial',14),command=lambda:btn_clicked('9'))
bt_clear = Button(mw,text='Clear',padx=72,pady=10,font=('Arial',14),command=clear,bg='lightgreen')
bt_add = Button(mw,text='+',padx=36,pady=10,font=('Arial',14),command=lambda:calc('add','+'))
bt_sub = Button(mw,text='-',padx=36,pady=10,font=('Arial',14),command=lambda:calc('sub','-'))
bt_mul = Button(mw,text='*',padx=36,pady=10,font=('Arial',14),command=lambda:calc('mul','*'))
bt_div = Button(mw,text='/',padx=36,pady=10,font=('Arial',14),command=lambda:calc('div','/'))
bt_equal = Button(mw,text='=',padx=36,pady=40,font=('Arial',14),command=equal,bg= 'red')

data.grid(row=0,column=0,columnspan=3,padx=10,pady=10)
bt7.grid(row=1,column=0,padx=2,pady=2)
bt8.grid(row=1,column=1,padx=2,pady=2)
bt9.grid(row=1,column=2,padx=2,pady=2)

bt4.grid(row=2,column=0,padx=2,pady=2)
bt5.grid(row=2,column=1,padx=2,pady=2)
bt6.grid(row=2,column=2,padx=2,pady=2)

bt1.grid(row=3,column=0,padx=2,pady=2)
bt2.grid(row=3,column=1,padx=2,pady=2)
bt3.grid(row=3,column=2,padx=2,pady=2)

bt0.grid(row=4,column=0,padx=2,pady=2)
bt_clear.grid(row=4,column=1,padx=2,pady=2,columnspan=2)
bt_equal.grid(row=5,column=2,padx=2,pady=2,rowspan=2)

bt_add.grid(row=5,column=0,padx=2,pady=2)
bt_sub.grid(row=5,column=1,padx=2,pady=2)
bt_mul.grid(row=6,column=1,padx=2,pady=2)
bt_div.grid(row=6,column=0,padx=2,pady=2)

mw.mainloop()