from tkinter import *
from tkinter import ttk
from PIL import ImageTk
from Signup import *
from tkinter import messagebox
from LoginDashboard import *
from PIL import Image


def signin():
    us1 = "Ayush"
    pw1 = "Ayush123"
    empty = ""
    if username.get() == us1 and Password.get() == pw1:
        messagebox.showinfo("Success","Login Successfully!!")
        loginDashboard()

    else:
        messagebox.showwarning("Login Failed","Username or Password is Wrong!!")

    

def login():
    global root, username, Password , B_login
    root= Tk()
    root.geometry("630x580+120+50")
    root.configure(bg="#0C96DB")

    Frame_1 = Frame(root , bg="white", height = 470 , width = 280)
    Frame_1.place(x= 300 , y = 55 )

    images=Image.open(r"C:\Users\admin\Desktop\Getting Started with Python\Tkinter\Img\logo.jpeg")
    resize=images.resize((150,150), Image.Resampling.LANCZOS)
    new =ImageTk.PhotoImage (resize)
    label = ttk.Label(root,image=new)
    label.place(x=70 , y=130)

    L_Student=Label(root,text="Student management System",fg="#000000", bg = "#0C96DB" ,bd = 0, font = ("Times New Roman",16))
    L_Student.place(x =32,y=300)
    
    L_login = Label(Frame_1,text="Log in ",bg="#0C96DB" ,fg="white", font = ("Times New Roman",23))
    L_login.place (x = 95 , y = 50)

    L_username  = Label(Frame_1,text="Username",fg="#000000", font = ("Times New Roman",13))
    L_username.place(x = 50 ,  y = 150)

    username = Entry(Frame_1,width = 20 , font = ("Times New Roman", 13) )
    username.insert(0,"Enter Username")
    username.place(x = 50 , y = 176)

    L_Password = Label(Frame_1,text="Password ",fg="#000000",font = ("Times New Roman",13))
    L_Password.place(x = 50 , y = 210)

    Password = Entry(Frame_1,width = 20, font = ("Times New Roman",13))
    Password.insert(0,"Enter Password " )
    Password.place(x =  50 ,y = 236)

    B_forgot_p = Button(Frame_1,text = "Forgot password?", fg = "#2602F0",font = ("Times New Roman",8) ,bg="white", bd=0 )
    B_forgot_p.place(x =150 , y = 267 )

    B_login=Button(Frame_1 ,command=signin, text ="Login", font = ("Times New Roman",13),bg="white" , bd = 0)
    B_login.place(x =110 , y = 300)

    B_create_acc = Button(Frame_1, command=signup, text = "Create account ", font = ("Times New Roman",13),bg="white" , bd = 0)
    B_create_acc.place(x = 78 , y = 340)

    root.mainloop() 

login()