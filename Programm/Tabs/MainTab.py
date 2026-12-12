import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Updown_choice import Up_down
from datetime import datetime

class Tab1:
    def __init__(self, master,update_action_f):
        
        self.master = master
        self.update_action = update_action_f

        self.Lable_Name = ctk.CTkLabel(self.master,text="Название мероприятия:",font=("Arial", 13))
        self.Lable_Name.grid(column=0,row=0,sticky="ew")

        self.entry_name = ctk.CTkEntry(self.master,font=("Arial", 13),placeholder_text="Введите сюда название...")
        self.entry_name.grid(column=1,row=0,sticky="ew",ipady=10,ipadx=20,pady=20,padx=(0,15),columnspan=2)

        self.entry_name.bind("<KeyRelease>", lambda event: self.update_action())
        # self.frame_DataTime = ctk.CTkFrame(self)
        # self.frame_DataTime.grid(column=1,row=1,sticky="ns",pady=(60,60),padx=0,columnspan=2) # <<--- Фрейм соединяющий дату и время
        
        # self.frame_DataTime.grid_rowconfigure(0,weight=0)
        # self.frame_DataTime.grid_rowconfigure(1,weight=1) # <<--- Настройка фрейма соединяющий дату и время
        # self.frame_DataTime.grid_rowconfigure(2,weight=0)
        
        

        self.Time_Frame = ctk.CTkFrame(self.master)
        
        self.Time_Frame.grid(column=1,row=1,pady=(20,10),padx=(7.5,0))
        self.Time_Frame.grid_columnconfigure(0, weight=2)
        self.Time_Frame.grid_columnconfigure(2,weight=1)
        self.Time_Frame.grid_columnconfigure(3,weight=2)


        self.Lable_o = ctk.CTkLabel(self.Time_Frame,text=":",font=("Arial",25))
        self.Lable_o.grid(column=1,row=0)

        HourList=["00", "01", "02", "03", "04", "05",
            "06", "07", "08", "09", "10", "11",
            "12", "13", "14", "15", "16", "17",
            "18", "19", "20", "21", "22", "23",
            "24"]

        MinutesList = [
            "00", "01", "02", "03", "04", "05", "06", "07", "08", "09",
            "10", "11", "12", "13", "14", "15", "16", "17", "18", "19",
            "20", "21", "22", "23", "24", "25", "26", "27", "28", "29",
            "30", "31", "32", "33", "34", "35", "36", "37", "38", "39",
            "40", "41", "42", "43", "44", "45", "46", "47", "48", "49",
            "50", "51", "52", "53", "54", "55", "56", "57", "58", "59"
        ]


        
        self.TimeHour = Up_down(self.Time_Frame,HourList)
        self.TimeHour.grid(column=0,row=0)

        self.TimeMin = Up_down(self.Time_Frame,MinutesList)
        self.TimeMin.grid(column=2,row=0)

        self.Time_Lable = ctk.CTkLabel(self.master,text="Время начала мероприятия:")
        self.Time_Lable.grid(column=0,row=1,padx=(0,7.5),pady=10)

        


        self.Data_Frame = ctk.CTkFrame(self.master)
        self.Data_Frame.grid(column=0,columnspan=2,row=2,sticky="ew",pady=10)
        self.Data_Frame.grid_columnconfigure(0,weight=1)
        self.Data_Frame.grid_columnconfigure(1,weight=1)


        current_year = datetime.now().year  

        self.YearBox = ctk.CTkComboBox(self.Data_Frame,values=[str(y) for y in range(current_year, current_year + 11)])
        self.YearBox.grid(column=1,row=0)

        self.LableYear = ctk.CTkLabel(self.Data_Frame,text="Год:")
        self.LableYear.grid(column=0,row=0)

        self.MonthBox = ctk.CTkComboBox(self.Data_Frame,values=[f"{d:02d}" for d in range(1, 13)])
        self.MonthBox.grid(column=1,row=1)

        self.LableMonth = ctk.CTkLabel(self.Data_Frame,text="Месяц:")
        self.LableMonth.grid(column=0,row=1)

        self.DayBox = ctk.CTkComboBox(self.Data_Frame,values= [f"{d:02d}" for d in range(1, 32)])
        self.DayBox.grid(column=1,row=2)

        self.LableDay = ctk.CTkLabel(self.Data_Frame,text="День:")
        self.LableDay.grid(column=0,row=2)

        

    def get_time(self):
        time = f"{self.TimeHour.get_info()}:{self.TimeMin.get_info()}"
        return time
    def get_data(self):
        data = f"{self.DayBox.get()}.{self.MonthBox.get()}.{self.YearBox.get()}"
        return data
    def get_name(self):
        name = self.entry_name.get()
        return name

        # self.entry_time = ctk.CTkEntry(self,placeholder_text="Время...")
        # self.entry_time.grid(column=0,row=1,pady=5,ipady=5,sticky="nw",padx=10)
        
        # self.entry_data = ctk.CTkEntry(self,placeholder_text="Дата...")
        # self.entry_data.grid(column=0,row=2,pady=5,ipady=5,sticky="sw",padx=10)