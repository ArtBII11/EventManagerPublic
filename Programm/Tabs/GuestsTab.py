import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path
from Table_class import Table





class Tab3 :
    def __init__(self, master,file_guests,fill_rows_f,form_file_doc_f,update_action_f):


        


        self.master=master
        self.file_guests=file_guests
        self.fill_rows = fill_rows_f
        self.form_file_doc = form_file_doc_f
        self.update_action = update_action_f


        self.master.grid_columnconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=2)
        self.master.grid_columnconfigure(2, weight=1) 
        # self.master.grid_columnconfigure(0, weight=2)
        # self.master.grid_columnconfigure(1, weight=3)

        self.tree_of_guests = Table(self.master,
                                    ("name", "email"),
                                    ("Имя","Email"),
                                    (180,200),
                                    self.file_guests,
                                    "Список гостей",
                                    self.fill_rows,
                                    self.update_action)

        self.tree_of_guests.grid(column=1,row=0,padx=10,pady=5,ipadx=40,sticky="nsew")

        self.tree_of_guests.TreeviewSelect(lambda event: self.fill_rows(self.master,self.tree_of_guests,event))

        self.btn_form_guest = ctk.CTkButton(self.master,
                                            text="📑 Прикрепить шаблон гостя",
                                            command=lambda:self.form_file_doc("guest",self.update_action),
                                            font=("Arial", 12, "bold"))
        
        self.btn_form_guest.grid(column=1, row=1, pady=(10,5),padx=5, ipady=10)

        

        

    def get_table_guests(self):
        return self.tree_of_guests