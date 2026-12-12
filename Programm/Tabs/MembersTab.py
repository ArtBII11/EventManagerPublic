import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table




class Tab2:
    def __init__(self,master,file_members,fill_rows_f,form_file_doc_f,attach_file_f,update_action_f):
        self.master = master


        self.master.grid_columnconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=2)
        self.master.grid_columnconfigure(2, weight=1)
        

        self.file_members = file_members
        self.fill_rows = fill_rows_f
        self.form_file_doc = form_file_doc_f
        self.attach_file = attach_file_f
        self.update_action = update_action_f

        self.tree_of_members = Table(self.master,("name", "email","role"),("Имя","Email","Роль")
                                     ,(140,160,80)
                                     ,self.file_members
                                     ,"Список участников"
                                     ,self.fill_rows
                                     ,self.update_action)
#,columnspan=2
        self.tree_of_members.grid(column=1,row=0,padx=5,pady=5,sticky="news")

        self.tree_of_members.TreeviewSelect(lambda event: self.fill_rows(self.master,self.tree_of_members,event))

        self.tree_of_members.change_theme()

        self.frame_but = ctk.CTkFrame(self.master)
        self.frame_but.grid(column=1,row=1,pady=5,padx=5)

        self.btn_form_member = ctk.CTkButton(self.frame_but,text="📑 Прикрепить шаблон участника",
                                             command=lambda:(self.form_file_doc("member",self.update_action,self.btn_form_member)),
                                             font=("Arial", 12, "bold"))
        
        self.btn_form_member.grid(column=0, row=0,ipady=10)

        self.btn_of_attach = ctk.CTkButton(self.frame_but,text="📑 Вложить сценарий",font=("Arial", 12, "bold"),command=lambda:self.attach_file(self.btn_of_attach))
        self.btn_of_attach.grid(column=1,row=0,ipady=10)



    def get_table_members(self):
        return self.tree_of_members