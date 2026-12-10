import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table




class Tab2:
    def __init__(self,master,file_members,fill_rows_f,form_file_doc_f):
        self.master = master

        self.master.grid_columnconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=3)
        self.master.grid_columnconfigure(2, weight=1)

        self.file_members = file_members
        self.fill_rows = fill_rows_f
        self.form_file_doc = form_file_doc_f

        self.tree_of_members = Table(self.master,("name", "email","role"),("Имя","Email","Роль")
                                     ,(140,160,80)
                                     ,self.file_members
                                     ,"Список участников"
                                     ,self.fill_rows)

        self.tree_of_members.grid(column=1,row=0,padx=10,pady=5,sticky="news")

        self.tree_of_members.TreeviewSelect(lambda event: self.fill_rows(self.master,None,event))

        self.btn_form_member = ctk.CTkButton(self.master,text="🧷 Прикрепить шаблон участника",command=lambda:self.form_file_doc("member"),font=("Arial", 12, "bold"))

        self.btn_form_member.grid(column=1, row=1, pady=15,padx=5, ipady=10)

        self.btn_of_attach = ctk.CTkButton(self.master,text="🧷 Вложить сценарий",font=("Arial", 12, "bold"))
        self.btn_of_attach.grid(column=1,row=2)

    def get_table_members(self):
        return self.tree_of_members