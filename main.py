from tkinter import *

window = Tk()
window.title("Miles to Kliometer Converter")
choice = StringVar(value = "Miles to Km")
window.config(bg="#f0f0f0")

## Calculator functions
def update_label():

    if choice.get() == "Miles to Km":
        label1.config(text = "Miles")
        label2.config(text = "Km")
    else:
        label1.config(text = "Km")
        label2.config(text = "Miles")

def calculate(event=None):
    try:
        if choice.get() == "Miles to Km":
            miles = float(input.get())
            km = miles * 1.609
            output.config(text= str(km))
        else:
            km = float(input.get())
            miles = km / 1.609
            output.config(text = miles)
    except ValueError:
        if input.get() == "":
            output.config(text= "")
        else:
            output.config(text = "Invalid input")

def delete_text(event):
    if input.get() == "0":
        input.delete(0, END)

def reset():
    input.delete(0, END)
    input.insert(0, "0")
    output.config(text= "0")

#widgets
default_value = StringVar(value= "0")
input = Entry(textvariable= default_value, width= 10)
input.grid(column=1, row= 0, padx=5, pady=5)
input.bind("<FocusIn>", delete_text)
input.bind("<KeyRelease>", calculate)

label1 = Label(font=("Arial", 12, "bold"))
label1.grid(column=2, row=0, padx=5, pady=5)

is_equal_to = Label(text="is equal to", font=("Arial", 12, "bold"))
is_equal_to.grid(column=0, row=1, padx=5, pady=5)

label2 = Label(font=("Arial", 12, "bold"))
label2.grid(column=2, row =1, padx=5, pady=5)

output = Label(text=input.get(), font=("Arial", 12, "bold") )
output.grid(column=1, row = 1, padx=5, pady=5)

button = Button(text="Reset", command= reset)
button.grid(column= 1, row= 2, padx=5, pady=5)
button.config(bg="lightblue")

# BI-Directional Conversion
miles_to_km = Radiobutton(text="miles to Km", variable=choice, value="Miles to Km", command=update_label)
miles_to_km.grid(column=0, row=3, padx=5, pady=5)
km_to_miles = Radiobutton(text="Km to Miles", variable=choice, value="Km to Miles", command=update_label)
km_to_miles.grid(column=1, row=3, padx=5, pady=5)

update_label()

if __name__ == '__main__':
    window.mainloop()
