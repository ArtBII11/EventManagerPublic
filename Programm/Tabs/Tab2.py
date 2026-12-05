import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *

CSV_FILE_MEMBERS = Path(__file__).resolve().parent.parent/"Data"/"members.csv"

class tab2(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.tree_of_members = Table(self.frame_g_m,("name", "email","role"),("Имя","Email","Роль")
                                     ,(140,160,80)
                                     ,CSV_FILE_MEMBERS
                                     ,"Список участников"
                                     ,self.fill_rows)

        self.tree_of_members.grid(column=1,row=1,padx=10,pady=5,sticky="nsew")

        self.tree_of_members.TreeviewSelect(lambda event: self.fill_rows(None,event))

        self.btn_form_member = ctk.CTkButton(self,text="Прикрепить шаблон участника",command=lambda:form_file_doc("member"),font=("Arial", 12, "bold"))

        self.btn_form_member.grid(column=0, row=0, pady=15,padx=5, ipady=10)