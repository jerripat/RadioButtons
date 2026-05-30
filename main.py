from tkinter import *
import ttkbootstrap as ttk

root = ttk.Window(themename="superhero")
root.title("Dynamic Radio Buttons")
root.geometry("500x500")

def clicker():
    my_label.config(text=f"You selected: {my_topping.get()}")

toppings = ["Pepperoni", "Mushrooms", "Onions", "Sausage", "Bacon", "Extra cheese"]
my_topping = StringVar()

for topping in toppings:
    ttk.Radiobutton(root, bootstyle='danger',text=topping, variable=my_topping, value=topping,command=clicker).pack(anchor=W)
my_button = ttk.Button(root, text="Submit", command=clicker)
my_button.pack(pady=20)

my_label = ttk.Label(root, text="You selected topping:")
my_label.pack(pady=20)

rb1 = ttk.Radiobutton(root,  bootstyle="Info toolbutton",
                      variable=my_topping,
                      text="Radio bth 1",
                      value="Radio Button 1",
                      command=clicker).pack(pady=10)
rb2 = ttk.Radiobutton(root,  bootstyle="Info toolbutton",
                      variable=my_topping,
                      text="Radio button 2",
                      value="Radio Button 2",
                      command=clicker).pack(pady=10)

my_frame = ttk.Frame(root)
my_frame.pack(pady=20)
my_scrollbar = ttk.Scrollbar(my_frame, orient=VERTICAL, bootstyle="rounded")
my_scrollbar.pack(side=RIGHT, fill=Y)
my_text = Text(my_frame,width=30,height=25, yscrollcommand=my_scrollbar.set)
my_text.pack(fill=BOTH, expand=True)

root.mainloop()