import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table



class Tab4:
    def __init__(self, master,file_spending,fill_rows_f,check_value_f,update_action_f):

        self.master = master

        self.master.grid_columnconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=2)
        self.master.grid_columnconfigure(2, weight=1)        

        self.master = master
        self.file_spending = file_spending
        self.fill_rows = fill_rows_f
        self.check_value = check_value_f
        self.update_action = update_action_f

        self.frame_budget_all = ctk.CTkFrame(self.master)
        self.frame_budget_all.grid(row=0, column=1,sticky="sewn",padx=20)

        self.frame_budget_all.grid_columnconfigure(0,weight=1)
        self.frame_budget_all.grid_columnconfigure(1,weight=2)
        # self.frame_budget_all.grid_columnconfigure(2,weight=1)

        self.lable_budget = ctk.CTkLabel(self.frame_budget_all,text="Нет проблем с бюджетом",font=("Arial",12))
        self.lable_budget.grid(row=0,column=0)


        self.tree_of_spending =Table(self.frame_budget_all,("name","cost","ry"),
        ("Название","Стоимость траты","Ответственный"),
        (140,100,150),
        self.file_spending,
        "Список трат",
        self.fill_rows,
        self.update_action)

           
        self.tree_of_spending.grid(row=2,column=0,columnspan=2,sticky="ew")
        self.tree_of_spending.TreeviewSelect(lambda event: self.fill_rows(self.master,self.tree_of_spending,event))
        
        self.ProgressBar_budget= ctk.CTkProgressBar(self.frame_budget_all)
        self.ProgressBar_budget.grid(row=1,column=0,columnspan=2,sticky="ew",ipady=5,padx=2,pady=5)


        self.budget1_var= ctk.StringVar()
        self.budget1_var.trace_add("write",lambda *args :self.check_value(self))
        self.budget1_var.set(0)
        
        
        self.entry_limit = ctk.CTkEntry(self.frame_budget_all,textvariable=self.budget1_var,placeholder_text="Введите сумму бюджета")
        self.entry_limit.grid(column=1,row=0,padx=10,sticky="we",ipady=10)

    def get_budget(self):
        return self.frame_budget_all, self.entry_limit
    def get_table_budget(self):
        return self.tree_of_spending
