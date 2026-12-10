import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path
from Table_class import Table





class Tab3 :
    def __init__(self, master,file_guests,fill_rows_f,form_file_doc_f):
        self.master=master
        self.file_guests=file_guests
        self.fill_rows = fill_rows_f
        self.form_file_doc = form_file_doc_f

        self.tree_of_guests = Table(self.master,("name", "email"),("Имя","Email"),(180,200),self.file_guests,"Список гостей",self.fill_rows)

        self.tree_of_guests.grid(column=0,row=0,padx=10,pady=5,ipadx=40,sticky="nsew")
        self.tree_of_guests.TreeviewSelect(lambda event: self.fill_rows(self,None,event))

        self.btn_form_guest = ctk.CTkButton(self.master,text="Прикрепить шаблон гостя",command=lambda:self.form_file_doc("guest"),font=("Arial", 12, "bold"))
        self.btn_form_guest.grid(column=0, row=1, pady=15,padx=5, ipady=10)

        

        

    def get_table_guests(self):
        return self.tree_of_guests