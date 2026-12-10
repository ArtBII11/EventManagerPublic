import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table




class Tab2(ctk.CTkFrame):
    def __init__(self, master,file_members,fill_rows_f,form_file_doc_f):
        super().__init__(master)

        self.tree_of_members = Table(self.master,("name", "email","role"),("Имя","Email","Роль")
                                     ,(140,160,80)
                                     ,file_members
                                     ,"Список участников"
                                     ,fill_rows_f)

        self.tree_of_members.grid(column=0,row=0,padx=10,pady=5,sticky="nsew")

        self.tree_of_members.TreeviewSelect(lambda event: fill_rows_f(self.master,None,event))

        self.btn_form_member = ctk.CTkButton(self,text="Прикрепить шаблон участника",command=lambda:form_file_doc_f("member"),font=("Arial", 12, "bold"))

        self.btn_form_member.grid(column=0, row=1, pady=15,padx=5, ipady=10)

    def get_table_members(self):
        return self.tree_of_members