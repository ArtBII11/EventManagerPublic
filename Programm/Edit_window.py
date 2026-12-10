import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *

from Tabs import Tab1, Tab2, Tab3, Tab4




CSV_FILE_MEMBERS =Path(__file__).resolve().parent.parent/"Data"/"members.csv"
CSV_FILE_GUESTS = Path(__file__).resolve().parent.parent/"Data"/"guests.csv"
CSV_FILE_SPENDING =Path(__file__).resolve().parent.parent/"Data"/"spending.csv"


class Edit_window_class(ctk.CTkToplevel):
    
    def __init__(self,master):
        super().__init__(master)
        self.title("Event manager (Создание/Заполнение)")
        self.geometry("700x500")
        self.resizable(False,False)
   
        self.tabedit =ctk.CTkTabview(self)

        self.tabedit.add("Главная")
        self.tabedit.add("Участники")
        self.tabedit.add("Гости")
        self.tabedit.add("Бюджет")

        self.tabedit.pack(fill="both", expand=True, padx=10, pady=(10,0))

        self.widtab1 = Tab1(self.tabedit.tab("Главная"))
        self.widtab1.grid()
        self.widtab2 = Tab2(self.tabedit.tab("Участники"),CSV_FILE_MEMBERS,fill_rows,form_file_doc)
        self.widtab2.grid()
        self.widtab3 = Tab3(self.tabedit.tab("Гости"),CSV_FILE_GUESTS,fill_rows,form_file_doc)
        self.widtab3.grid()
        self.widtab4 = Tab4(self.tabedit.tab("Бюджет"),CSV_FILE_SPENDING,fill_rows,check_value)
        self.widtab4.grid()



        self.FrameStatus = ctk.CTkFrame(self)
        self.FrameStatus.pack(ipady=10)

        self.TextStatus = ctk.CTkLabel(self.FrameStatus)
        self.TextStatus.pack(side="left",padx=(10,5),pady=10)

        self.btn_send = ctk.CTkButton(
            self.FrameStatus, text="Разослать всем пользователям", command=lambda: send_emails(self.widtab1,self.widtab2,self.widtab3),font=("Arial", 12, "bold"))
        self.btn_send.pack(side="right",padx=(5,10),pady=10)


        self.protocol("WM_DELETE_WINDOW", self.on_close)

        # self.entry_limit.bind("<Return>",self.enter_function_input)

    def on_close(self):
        """Функция срабатывает при закрытии окна настроек на крестик"""
        self.master.deiconify()  # Показываем главное окно обратно
        self.destroy()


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
