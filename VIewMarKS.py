from tkinter import *
from tkinter import ttk
import tkinter as tk
from AddMarks import *

def Marks():
    root3= Toplevel()
    root3.geometry("630x580+120+50")
    root3.configure(bg="#0C96DB")

    frame_3 = Frame(root3 , bg = "white", height = 500 , width = 590 )
    frame_3.place(x = 20 , y = 60 ) 

    L_Student_marks=Label(root3, text = "Student marks" , fg="white", bg = "#0C96DB" ,bd = 0, font = ("Times New Roman",20) )
    L_Student_marks.place(x = 240 , y = 20) 

    L_Select = Label(frame_3, text = "Select :" , fg="black", bg = "white" ,bd = 0, font = ("Times New Roman",18))
    L_Select.place(x = 40 , y = 20)

    L_Select_value = ["Weekly test 1" , "Weekly test 2" , "Weekly test 3"]
    L_Select_combobox = ttk.Combobox(frame_3, value = L_Select_value ,width = 40 , height = 50 )
    L_Select_combobox.place(x = 120 , y = 25)

    B_Add = Button(frame_3 , text = "Add" , command = Addmarks , fg = "white" , bg ="#0C96DB" , bd = 0, font = ("Times New Roman",18))
    B_Add.place(x = 450 , y = 15 )

    frame_4 = Frame(frame_3 , bg = "#808080", height = 380 , width = 550 )
    frame_4.place(x = 20 , y = 100 )

    table = ttk.Treeview(frame_4, height=30 ,columns = ( "Id" , "Name" , "Marks obtained"), show="headings")
    table.heading("Id" , text= "ID" )
    table.heading("Name" , text = "Name")
    table.heading("Marks obtained" , text = "Marks obtained")
    
    table.column("Id" , width = 150)
    table.column("Name" , width = 200)
    table.column("Marks obtained" , width = 200)

    table.pack()

    root3.mainloop()
