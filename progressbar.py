from tkinter import *
from tkinter.ttk import *
screen=Tk()
screen.title("Window")
screen.geometry("600x470")
screen.config(background="lightyellow")
p = Progressbar(screen, orient="horizontal", length=250, mode="indeterminate")
def updateval():
    import time
    if p["value"] < 100:
        p["value"] += 20
        if p["value"] >= 100:
            p["value"] -= 10
    # p.start(10)
    # p.stop()

            
        
    # p["value"]=20
    # screen.update_idletasks()
    # time.sleep(0.5)
    # p["value"]=40
    # screen.update_idletasks()
    # time.sleep(0.5)
    # p["value"]=20
    # screen.update_idletasks()
    # time.sleep(0.5)
p.place(x=200, y=250)
Button(screen, text="Increase", command=updateval).place(x=100, y=200)
screen.mainloop()