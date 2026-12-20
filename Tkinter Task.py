import tkinter as tk
root = tk.Tk()
root.title("My Calculator App")
root.geometry("400x700")
root.resizable(False, False)

main_lbl = tk.Label(root, text="Number 1")
main_lbl.pack()

num1 = tk.Entry(root)
num1.pack()

main_lbl2 = tk.Label(root, text="Number 2")
main_lbl2.pack()

num2 = tk.Entry(root)
num2.pack()

lbl3 = tk.Label(root, text="Student Calculator")
lbl3.pack()

choice = tk.StringVar(value="Addition")

radio1 = tk.Radiobutton(root, text="Addition", variable=choice, value="Addition")
radio1.pack()

radio2 = tk.Radiobutton(root, text="Subtraction", variable=choice, value="Subtraction")
radio2.pack()

check = tk.Checkbutton(root, text="Show Message")
check.pack()

lbl4 = tk.Label(root, text="Select Number")
lbl4.pack()

spin = tk.Spinbox(root, from_=1, to=10)
spin.pack()

lbl5 = tk.Label(root, text="Select Size")
lbl5.pack()

scale = tk.Scale(root, from_=10, to=30, orient="horizontal")
scale.pack()

lbl6 = tk.Label(root, text="Select Subject")
lbl6.pack()

subject = tk.StringVar(value="Python")

menu = tk.OptionMenu(root, subject, "Python", "Java", "Networking")
menu.pack()

lbl7 = tk.Label(root, text="Subjects List")
lbl7.pack()

listbox = tk.Listbox(root, height=3)
listbox.pack()

listbox.insert(1, "Python")
listbox.insert(2, "Cyber Security")
listbox.insert(3, "Networking")

lbl8 = tk.Label(root, text="Enter Comments")
lbl8.pack()

text = tk.Text(root, height=2, width=25)
text.pack()

frame = tk.Frame(root)
frame.pack(pady=5)

canvas = tk.Canvas(frame, width=100, height=40, bg="lightblue")
canvas.pack()

canvas.create_text(50, 20, text="Welcome")

group = tk.LabelFrame(root, text="Student Information")
group.pack()

student = tk.Label(group, text="Name: Student")
student.pack()

scroll = tk.Scrollbar(root)
scroll.pack(side="right", fill="y")

def click():

    v1 = int(num1.get())
    v2 = int(num2.get())

    if choice.get() == "Addition":
        r = v1 + v2
    else:
        r = v1 - v2

    res.config(text="Result=" + str(r))


login_btn = tk.Button(root, text="Calculate", command=click)
login_btn.pack()


clear_btn = tk.Button(root, text="Clear", command=lambda: (num1.delete(0, tk.END), num2.delete(0, tk.END), res.config(text="Result")))
clear_btn.pack()

res = tk.Label(root, text="Result")
res.pack()

root.mainloop()
