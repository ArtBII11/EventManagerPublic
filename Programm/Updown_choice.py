import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *



class Up_down(ctk.CTkFrame):
    def __init__(self, master,list=None):
        super().__init__(master)

        self.list_v = list

        self.Frame = ctk.CTkFrame(self)
        self.Frame.grid(column=0,row=0)

        self.UP_b = ctk.CTkButton(self.Frame,text="▲",command=lambda:self.edit("up"),width=100)
        self.UP_b.grid(column=0,row=0)

        self.Lable = ctk.CTkLabel(self.Frame,font=("Arial",25))
        self.Lable.grid(column=0,row=1,pady=10)
        print(self.list_v[0])
        self.Lable.configure(text=str(self.list_v[0]))


        self.DOWN_b = ctk.CTkButton(self.Frame,text="▼",command=lambda:self.edit("down"),width=100)
        self.DOWN_b.grid(column=0,row=2)


    def edit(self,which_way):
        if not self.list_v:
            return
        element = self.Lable.cget("text")
        id = self.list_v.index(f"{element}")
        if which_way =="up":
            if len(self.list_v)-1 < id+1:
                id = -1
            self.Lable.configure(text=f"{self.list_v[id+1]}")
        elif which_way =="down":
            if id-1 <= -1:
                id = len(self.list_v)
            self.Lable.configure(text=f"{self.list_v[id-1]}")

    def get_info(self):
        return self.Lable.cget("text")

    