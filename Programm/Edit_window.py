import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *

from Tabs.Tab1 import Tab1
from Tabs.Tab2 import Tab2
from Tabs.Tab3 import Tab3
from Tabs.Tab4 import Tab4

# CSV_FILE_MEETTINGS = r"D:\EM\pythonEventManager\Data\мeetings.csv"
# CSV_FILE_MEETTINGS = Path(__file__).resolve().parent.parent / "Data" / "meetings.csv"

CSV_FILE_MEMBERS =Path(__file__).resolve().parent.parent/"Data"/"members.csv"
CSV_FILE_GUESTS = Path(__file__).resolve().parent.parent/"Data"/"guests.csv"
CSV_FILE_SPENDING =Path(__file__).resolve().parent.parent/"Data"/"spending.csv"


class Edit_window_class(ctk.CTkToplevel):
    
    def __init__(self,master):
        super().__init__(master)
        self.title("Event manager (Editing)")
        self.geometry("700x500")
   
        # self.grid_columnconfigure(0, weight=1)  
        # self.grid_columnconfigure(1, weight=1) 
        # self.grid_columnconfigure(2, weight=1)   




        # self.frame_g_m = ctk.CTkFrame(self)
        # self.frame_g_m.grid(column=0,row=1,rowspan=2)
        # self.frame_g_m.grid_rowconfigure(0, weight=1)  
        # self.frame_g_m.grid_rowconfigure(1, weight=1)       
        # self.frame_g_m.grid_columnconfigure(1, weight=1)
        # self.frame_g_m.grid_columnconfigure(2, weight=0) 
        # self.frame_g_m.grid_columnconfigure(0, weight=0)    




        self.tabedit =ctk.CTkTabview(self)

        self.tabedit.add("Главная")
        self.tabedit.add("Участники")
        self.tabedit.add("Гости")
        self.tabedit.add("Бюджет")

        self.tabedit.pack(fill="both", expand=True, padx=10, pady=10)

        self.widtab1 = Tab1(self.tabedit.tab("Главная"))
        self.widtab1.grid()
        self.widtab2 = Tab2(self.tabedit.tab("Участники"),CSV_FILE_MEMBERS)
        self.widtab2.grid()
        self.widtab3 = Tab3(self.tabedit.tab("Гости"),CSV_FILE_GUESTS)
        self.widtab3.grid()
        self.widtab4 = Tab4(self.tabedit.tab("Бюджет"),CSV_FILE_SPENDING)
        self.widtab4.grid()


        # self.btn_send = ctk.CTkButton(
        #     self, text="Разослать всем пользователям", command=lambda: send_emails(self),font=("Arial", 12, "bold"))

        # self.btn_send.grid(column=2, row=4, pady=15, ipady=10)


        # self.entry_limit.bind("<Return>",self.enter_function_input)


    def load_data_from_csv(self,csv_file):
        """Функция загрузки данных из CSV-файла."""
        if not os.path.exists(csv_file):
            self.create_test_csv(csv_file)

        data = []
        try:
            with open(csv_file, mode="r", encoding="utf-8-sig") as f:
                reader = csv.reader(f, delimiter=";")
                next(reader)  # Пропускаем заголовок

                for row in reader:
                    if row:  # Проверка на пустые строки
                        data.append(row)
        except Exception as e:
            messagebox.showerror(
                "Ошибка", f"Не удалось прочитать файл {csv_file}:\n{e}"
            )
        return data


    # def create_test_csv(self,csv_file): #                  <-- Функция находится в доработке
    #     """Создает тестовый файл, если его не существует."""
    #     if csv_file == CSV_FILE_MEETTINGS:
    #         test_data = [
    #             ["id", "name", "email", "role"],
    #             ["1", "Алексей", "", "Админ"],  
    #         ]
    #     elif csv_file == CSV_FILE_MEMBERS:
    #         test_data = [
    #                 ["name_of_meet", "date", "time"],
    #                 ["Met", "02.04.26", "02.04.26"],  
    #                 ["et2", "02.04.26", "02.04.26"],
    #                 ["IRL", "02.04.26", "02.04.26"],
    #             ]
    #     elif csv_file == CSV_FILE_GUESTS:
    #         test_data = [
    #                     ["id", "name", "email"],
    #                     ["1", "Артём Бируля", ""],  
    #                 ]
    #     with open(csv_file, mode="w", encoding="utf-8-sig", newline="") as f:
    #         writer = csv.writer(f, delimiter=";")
    #         writer.writerows(test_data)


    def check_value(self,*args):
        try:


            
            limit = self.budget1_var.get().strip()
            limit = float(limit)

            all_data_spending = self.tree_of_spending.tree.get_children()

            spend = limit

            for i in range(0,len(self.tree_of_spending.tree.get_children())):
                fh = all_data_spending[i]
                name = self.tree_of_spending.tree.item(fh)["values"]
                quantity = name[1]
                price = name[2]
                spend -= (float(price)*float(quantity))
            
            print("Потрачено:", spend)
            print("Лимит:", limit)

            


            if limit == 0:
                self.lable_budget.configure(text="Введи бюджет больше нуля")
                self.ProgressBar_budget.configure(progress_color="#FCFDFB",fg_color="#8A8A8A")

            elif spend<0 :
                self.lable_budget.configure(text=f"Не хватает {round(abs(spend))} денег ")
                self.ProgressBar_budget.set(round(limit/(limit-spend),3))
                print(round(limit/(spend-limit),3))
                self.ProgressBar_budget.configure(progress_color="#42B32C",fg_color="#872222")
            elif spend>0:
                self.lable_budget.configure(text=f"В запасе на {round(spend)} денег ")
                self.ProgressBar_budget.set(round((limit-spend)/limit,3))
                print((spend-limit)/limit)
                self.ProgressBar_budget.configure(progress_color="#42B32C",fg_color="#2F821E")

            elif spend==0:
                        self.lable_budget.configure(text=f"Тютелька в тютельку!")
                        self.ProgressBar_budget.set(round(abs((limit-spend)/limit),3))
            
                
                
                
        except ValueError:
            if limit == "":
                self.lable_budget.configure(text="Вводите цифры, пожалуйста.")
            else:
                    self.lable_budget.configure(text="Вы вводите не цифры!")
            self.ProgressBar_budget.configure(progress_color="#FCFDFB",fg_color="#8A8A8A")
