from tkinter import*

window = Tk()
window.geometry('300x300')
window.config(bg = 'black')

l1 = Label(window, bg = 'yellow', text = 'Enter template name')
l2 = Label(window, bg = 'green', text = 'Enter project name')
e1 = Entry(window)
e2 = Entry(window)
b1 = Button(window, bg = 'red', text = 'Create repl', bd = 5)

l1.place(x = 100, y = 0)
e1.place(x=95, y = 20)
l2.place(x = 105, y = 50)
e2.place(x=95, y =70)
b1.place(x = 121, y = 100)

window.mainloop()