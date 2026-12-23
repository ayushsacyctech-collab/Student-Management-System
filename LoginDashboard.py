from tkinter import *
from tkinter import ttk
import tkinter as tk
from VIewMarKS import * 
from Add_Student import *

def loginDashboard():
    global root2, username, Password
    root2= Toplevel()
    root2.geometry("630x580+120+50")
    root2.configure(bg="#0C96DB")

    names = ["Ayush" , "Yash" , "A" , "B"]

    frame_3 = Frame(root2 , bg = "white", height = 540 , width = 590 )
    frame_3.place(x = 20 , y = 20 )

    frame_4 = Frame(root2 , bg = "white", height = 535 , width = 117 )
    frame_4.place(x = 500 , y = 20)
    
    table = ttk.Treeview(frame_3, height=30 ,columns = ( "Id" , "Names" , "Ph_no" , "class" , "course" , "Address" , "Age" , "Gender"), show="headings")
    table.heading("Id", text = "Id")
    table.heading("Names" , text = "Name")
    table.heading("Ph_no" , text = "Ph_no")
    table.heading("class" , text = "class")
    table.heading("course" , text = "course")
    table.heading("Address" , text = "Address")
    table.heading("Age" , text = "Age")
    table.heading("Gender" , text = "Gender")

    table.column("Id", width=10)
    table.column("Names" , width =100)
    table.column("Ph_no" , width =80)
    table.column("class" , width =50)
    table.column("course" , width = 55)
    table.column("Address" , width = 80)
    table.column("Age" , width = 40 )
    table.column("Gender" , width = 60)

    table.insert("",tk.END, values= (1, "A", "9439934", "V", "Python", "Senapati", "4", "M")  )
    table.insert("" , tk.END,values = (2 , "B" , "1234567890" , "VI" , "C++", "Manipur" , "12" , "male") )
    table.insert("" , tk.END,values = (3 , "C" , "2345678901" , "IX" , "WEB" , "senpati" , "16","male" ))
    table.insert("" , tk.END,values = (3 , "C" , "2345678901" , "IX" , "WEB" , "senpati" , "17","male" ))
    table.insert("" , tk.END,values = (3 , "C" , "2345678901" , "IX" , "WEB" , "senpati" ,"18","male" ))
    table.pack()

    B_Update = Button(frame_4, text = "Update " ,  bg = "#0C96DB" , fg = "white" , font = ("Times New Roman " , 14)  )
    B_Update.place(x = 16 , y =  135)

    B_Add_Student =  Button(frame_4 , text = "Add Student" ,command = ADD, bg = "#0C96DB" , fg = "white" , font = ("Times New Roman " , 13) )
    B_Add_Student.place(x = 6 , y = 200)

    B_Delete_Student =  Button(frame_4 , text = "Delete Student" , bg = "#0C96DB" , fg = "white" , font = ("Times New Roman " , 11) )
    B_Delete_Student.place(x = 3 , y = 260)

    B_Marks =  Button(frame_4 , text = " View Marsks " , command = Marks, bg = "#0C96DB" , fg = "white" , font = ("Times New Roman " , 12) )
    B_Marks.place(x = 2 , y = 315)
    
    
    root2.mainloop()