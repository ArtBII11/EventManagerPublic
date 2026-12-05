import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *



class tab1(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.entry_name = ctk.CTkEntry(self,font=("Arial", 13),placeholder_text="Введите сюда название...")
        self.entry_name.grid(column=1,row=0,sticky="ew",ipady=10,ipadx=20,pady=20,padx=(0,15),columnspan=2)
        
        self.frame_DataTime = ctk.CTkFrame(self)
        self.frame_DataTime.grid(column=1,row=1,sticky="ns",pady=(60,60),padx=0,columnspan=2) # <<--- Фрейм соединяющий дату и время
        
        self.frame_DataTime.grid_rowconfigure(0,weight=0)
        self.frame_DataTime.grid_rowconfigure(1,weight=1) # <<--- Настройка фрейма соединяющий дату и время
        self.frame_DataTime.grid_rowconfigure(2,weight=0)
        
        self.entry_time = ctk.CTkEntry(self.frame_DataTime,placeholder_text="Время...")
        self.entry_time.grid(column=0,row=0,pady=5,ipady=5,sticky="nw",padx=10)
        
        self.entry_data = ctk.CTkEntry(self.frame_DataTime,placeholder_text="Дата...")
        self.entry_data.grid(column=0,row=2,pady=5,ipady=5,sticky="sw",padx=10)