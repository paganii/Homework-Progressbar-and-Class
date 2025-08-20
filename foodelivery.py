from tkinter import *
from tkinter import messagebox

screen=Tk()
screen.title("Title")
screen.geometry("600x470")
screen.config(background="red")

Label(screen, text="Email", font=("Poppins Bold", 14)).place(x=30, y=20)
Label(screen, text="Password", font=("Poppins Bold", 14)).place(x=340, y=20)
email = Entry(screen, text="") # Asks users for input
email.place(x=30, y=77) # Positions entry widget
password = Entry(screen, text="") # Asks users for input
password.place(x=340, y=77) # Positions entry widget

Label(screen, text="What food would you like: Chicken Sandwich, B.L.T, Vegetable Sandwich? Click None if none.").place(x=15, y=160)
foodans = Entry(screen, text="")
foodans.place(x=15, y=189)
Label(screen, text="What beverage would you like: Cola, Sprite, Fanta, or Beer?.").place(x=15, y=220)
drinkans = Entry(screen, text="")
drinkans.place(x=15, y=249)
Label(screen, text="What dessert would you like: Ice cream, Ice Lolly, or Chocolate Cake?.").place(x=15, y=285)
dessertans = Entry(screen, text="")
dessertans.place(x=15, y=315)
def submission():
    messagebox.showinfo("Notification", "Your order has been placed.")
Button(screen, text="Submit Order", command=submission).place(x=300, y= 360)
screen.mainloop()
