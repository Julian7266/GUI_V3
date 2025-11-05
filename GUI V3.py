from tkinter import *
import tkinter.messagebox

root = Tk()

space = ""
root.title(80 * space + "Multiplication Table")
root.geometry("644x472+440+100")

enterNum = StringVar()


baseFrame = Frame(root, bd=14, bg='cadetblue', relief=RIDGE)
baseFrame.grid()


LeftFrame = Frame(baseFrame, bd=7, width=350, height=540, relief=RIDGE)
LeftFrame.grid(row=0, column=0)


RightFrame = Frame(baseFrame, bd=7, width=350, height=540, relief=RIDGE)
RightFrame.grid(row=0, column=1)


def Timetable():
    txtResult.delete(1.0, END)
    m = (enterNum.get())


    if m.isdigit():
        m = int(m)
        for x in range(1, 13):
            txtResult.insert(END, (x), '\t', "x", '\t', (m), '\t', "=", "\t", (x * m))
            txtResult.insert(END, '\n\n')
        return True
    else:
       tkinter.messagebox.showwarning("Error", "Invalid data, Numbers only")
       enterNum.set("")
       return False


def iQuit():
    iQuit = tkinter.messagebox.askyesno("Multiplication Table", "Confirm if you want to Quit")
    if iQuit > 0:
        root.destroy()
    else:
        txtResult.delete(1.0, END)


def iReset():
    iQuit = tkinter.messagebox.askyesno("Multiplication Table", "Confirm if you want to Reset")
    if iQuit > 0:
        txtResult.delete(1.0, END)
        enterNum.set("")

TitleLabel = Label(RightFrame, text="Multiplication Table", font=('arial', 20, 'bold'))
TitleLabel.grid(row=0, column=0)


txtResult = Text(RightFrame, font=('arial', 10, 'bold'), bd=10, width=30, height =23)
txtResult.grid(row=1, column=0)


Title = Label(LeftFrame, text="Enter A Number", font=('arial', 20, 'bold'))
Title.grid(row=0, column=0)


txtInput = Entry(LeftFrame, textvariable=enterNum, bd=10, font=('arial', 20, 'bold'), justify='center')
txtInput.grid(row=1, column=0)


btnMultiple = Button(LeftFrame, text="Multiplication", bd=10, font=('arial', 20, 'bold'),width=16,
                     command=Timetable)
btnMultiple.grid(row=2, column=0, pady=20)

btnReset = Button(LeftFrame, text="Reset", bd=10, font=('arial', 20, 'bold'),width=16,
                  command=iReset)
btnReset.grid(row=3, column=0, pady=20)

btnQuit = Button(LeftFrame, text="Quit", bd=10, font=('arial', 20, 'bold'),width=16,
                 command=iQuit)
btnQuit.grid(row=4, column=0, pady=20)

root.mainloop()

                 
    
