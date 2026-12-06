import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path
from Table_class import Table





class Tab3 (ctk.CTkFrame):
    def __init__(self, master,file_guests,fill_rows_f,form_file_doc_f):
        super().__init__(master)

        self.tree_of_guests = Table(self.master,("name", "email"),("Имя","Email"),(180,200),file_guests,"Список гостей",fill_rows_f)

        self.tree_of_guests.grid(column=0,row=0,padx=10,pady=5,ipadx=40,sticky="nsew")
        self.tree_of_guests.TreeviewSelect(lambda event: fill_rows_f(self.master,None,event))

        self.btn_form_guest = ctk.CTkButton(self,text="Прикрепить шаблон гостя",command=lambda:form_file_doc_f("guest"),font=("Arial", 12, "bold"))
        self.btn_form_guest.grid(column=0, row=1, pady=15,padx=5, ipady=10)

        

    def get_table_guests(self):
        return self.tree_of_guests