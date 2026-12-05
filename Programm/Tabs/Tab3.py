import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *


CSV_FILE_GUESTS = Path(__file__).resolve().parent.parent/"Data"/"guests.csv"

class tab3 (ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.tree_of_guests = Table(self("name", "email"),("Имя","Email"),(180,200),CSV_FILE_GUESTS,"Список гостей",self.fill_rows)

        self.tree_of_guests.grid(column=1,row=0,padx=10,pady=5,ipadx=40,sticky="nsew")
        self.tree_of_guests.TreeviewSelect(lambda event: self.fill_rows(None,event))

        self.btn_form_guest = ctk.CTkButton(self,text="Прикрепить шаблон гостя",command=lambda:form_file_doc("guest"),font=("Arial", 12, "bold"))
        self.btn_form_guest.grid(column=1, row=0, pady=15,padx=5, ipady=10)