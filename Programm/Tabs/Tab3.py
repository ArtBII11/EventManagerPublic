import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *



class Tab3 (ctk.CTkFrame):
    def __init__(self, master,file_guests):
        super().__init__(master)

        self.tree_of_guests = Table(self.master,("name", "email"),("Имя","Email"),(180,200),file_guests,"Список гостей",fill_rows)

        self.tree_of_guests.grid(column=1,row=0,padx=10,pady=5,ipadx=40,sticky="nsew")
        self.tree_of_guests.TreeviewSelect(lambda event: fill_rows(self.master,None,event))

        self.btn_form_guest = ctk.CTkButton(self,text="Прикрепить шаблон гостя",command=lambda:form_file_doc("guest"),font=("Arial", 12, "bold"))
        self.btn_form_guest.grid(column=1, row=0, pady=15,padx=5, ipady=10)