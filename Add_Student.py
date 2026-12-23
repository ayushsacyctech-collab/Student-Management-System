from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox

def submit(): 
   print(username.get() , password.get() , Ph_no.get() , Class.get() , Course.get() , Address.get() , Age.get() , Gender.get())

def ADD():
    global root5, username , password , Ph_no ,Class , Course , Address , Age , Gender
    root5= Toplevel()
    root5.geometry("630x580+120+50")
    root5.configure(bg="#0C96DB")
    
    Frame_2 = Frame(root5 , bg="white", height = 280 , width = 500)
    Frame_2.place(x= 65 , y = 260)
    

    image=Image.open(r"C:\Users\admin\Desktop\Getting Started with Python\Tkinter\Img\logo-Photoroom.png")
    resize=image.resize((150,150), Image.Resampling.LANCZOS)
    new =ImageTk.PhotoImage (resize)
    label = ttk.Label(root5,image=new)
    label.place(x= 225 , y = 40)

    L_Student=Label(root5,text="Student management System",fg="#000000", bg = "#0C96DB" ,bd = 0, font = ("Times New Roman",17))
    L_Student.place(x =170,y=210)

    L_Add_Student=Label(Frame_2,text="ADD Student",fg="white", bg="#0C96DB" ,bd = 0, font = ("Times New Roman",17))
    L_Add_Student.place(x = 170 , y = 20)

    L_username  = Label(Frame_2,text="Username",fg="#000000", font = ("Times New Roman",13))
    L_username.place(x = 50 ,  y = 70)

    username = Entry(Frame_2,width = 20)
    username.insert(0,"Enter Username")
    username.place(x = 49 , y = 90)

    L_password  = Label(Frame_2,text="Password",fg="#000000", font = ("Times New Roman",13))
    L_password.place(x = 50 ,  y = 115)

    password = Entry(Frame_2,width = 20)
    password.insert(0,"Enter Password")
    password.place(x = 49 , y = 135)

    L_PH_no = Label(Frame_2,text="Ph.no ",fg="#000000", font = ("Times New Roman",13))
    L_PH_no.place(x = 50 , y = 160)

    Ph_no = Entry(Frame_2,width = 20)
    Ph_no.insert(0,"Enter your Ph.no " )
    Ph_no.place(x =  49 ,y = 180)
    
    L_Class = Label(Frame_2,text="Class ",fg="#000000", font = ("Times New Roman",13))
    L_Class.place(x = 50 , y = 205)

    Class = Entry(Frame_2,width = 20)
    Class.insert(0,"Enter your class " )
    Class.place(x =  49 ,y = 225)

    L_Course = Label(Frame_2,text="Course",fg="#000000", font = ("Times New Roman",13))
    L_Course.place(x = 280 , y =63 )

    course_value = ["Python" , "MySQL" , "HTML" , "WEB" ]
    Course = ttk.Combobox(Frame_2, value = course_value ,width = 20)
    Course.place(x =  279 ,y = 86)

    L_Address = Label(Frame_2,text="Address",fg="#000000", font = ("Times New Roman",13))
    L_Address.place(x = 280 , y = 110)

    Address = Entry(Frame_2,width = 20)
    Address.insert(0,"Enter your Address " )
    Address.place(x =  279 ,y = 132)
    
    L_Age = Label(Frame_2,text="Age",fg="#000000", font = ("Times New Roman",13))
    L_Age.place(x = 280 , y = 155 )

    Age = Entry(Frame_2,width = 20)
    Age.insert(0,"Enter your Age" )
    Age.place(x =  279 ,y = 178)

    L_Gender = Label(Frame_2,text="Gender",fg="#000000", font = ("Times New Roman",13))
    L_Gender.place(x = 280 , y = 202 )


    A_Gender = ["Male" , "Female" , "Other"]
    Gender = ttk.Combobox(Frame_2, value = A_Gender ,width = 20)
    Gender.place(x =  279 ,y = 222)
    
    B_signup=Button(Frame_2 , text ="ADD", command = submit, font = ("Times New Roman",15),bg="white" , bd = 0)
    B_signup.place(x =190 , y = 240)
    
    
    

    root5.mainloop() 


