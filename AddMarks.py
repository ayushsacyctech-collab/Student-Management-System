from tkinter import *
from tkinter import ttk
import tkinter as tk

def Addmarks():
    root4= Toplevel()
    root4.geometry("630x580+120+50")
    root4.configure(bg="#0C96DB")

    frame_4 = Frame(root4, bg = "white" , height = 500 ,width = 590 )
    frame_4.place(x = 20 , y = 60)

    L_add_marks = Label(root4 , text = "Add marks" , bg = "#0C96DB" , fg = "white" ,  font = ("Times New Roman", 20 ))
    L_add_marks.place(x = 250 , y = 20  )

    L_Exam_name = Label(frame_4 , text = "Enter Exam Name :" , bg = "white" , fg = "black" , font = ("Times New Roman" ,18))
    L_Exam_name.place(x = 60 , y =  30)

    Exam_name = Entry(frame_4 , bd = 2 , width = 30 , font  = ("Times New Roman" , 14) )
    Exam_name.place(x = 265 , y = 35)

    L_Select_course = Label(frame_4 , text = "Select Course:" , bg = "white" , fg = "black" , font = ("Times New Roman" ,18))
    L_Select_course.place(x = 60 , y = 70)

    Select_combobox = ["Python" , "HTML" , "WEB" , "Microsoft "]
    Select_course = ttk.Combobox(frame_4 ,values = Select_combobox, width = 30 , font  = ("Times New Roman" , 14) )
    Select_course.place(x = 215 , y = 75 )

    frame_3 = Frame(frame_4 , bg = "white", height = 365 , width = 550 )
    frame_3.place(x = 20 , y = 120 )  

    table = ttk.Treeview(frame_3, height=20 ,columns = ( "Id" , "Name" , "Enter Marks"), show="headings")
    table.heading("Id" , text= "ID" )
    table.heading("Name" , text = "Name")
    table.heading("Enter Marks" , text = "Enter marks")
    

    table.column("Id" , width = 150)            
    table.column("Name" , width =200)        
    table.column("Enter Marks" , width = 200 ) 

    table.pack()
    
    root4.mainloop()
    