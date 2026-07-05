from tkinter import *
from datetime import datetime

temp = 0
after_id = ''

def tick():
    global temp, after_id
    after_id = root.after(1000, tick)
    f_temp = datetime.fromtimestamp(temp).strftime("%M:%S")
    label1.config(text=str(f_temp))
    temp += 1

def start_tick():
    btnStart.pack_forget()
    btnStop.pack()
    tick()

def stop_tick():
    btnStop.pack_forget()
    btnContinue.pack()
    btnReset.pack()
    root.after_cancel(after_id)


def continue_tick():
    btnStop.pack()
    btnContinue.pack_forget()
    btnReset.pack_forget()
    tick()

def reset():
    global temp
    temp = 0
    label1.config(text='00:00')
    btnReset.pack_forget()
    btnContinue.pack_forget()
    btnStart.pack()


root = Tk() # створення головного вікна
root.title("Секундомір") # заголовок вікна
root.resizable(width=False, height=False) # заборона зміни розміру вікна
root.geometry("300x200") # розмір вікна

label1=Label(root, width=10, font=("Arial", 20), text='00:00') # створення заголовка
label1.pack(pady=20)

btnStart=Button(root, text='Старт', width=10, font=("Arial", 15), command=start_tick) # створення кнопки старт
btnStop=Button(root, text='Стоп', width=10, font=("Arial", 15), command=stop_tick) # створення кнопки стоп
btnContinue=Button(root, text='Продовжити', width=10, font=("Arial", 15), command=continue_tick) # створення кнопки продовження
btnReset=Button(root, text='Скинути', width=10, font=("Arial", 15), command=reset) # створення кнопки скидання        



btnStart.pack()
btnStop.pack()




root.mainloop() # запуск головного циклу програми