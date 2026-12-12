import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *

# from Tabs import Tab1, Tab2, Tab3, Tab4
from Tabs.BudgetTab import Tab4 as BudgetTab
from Tabs.GuestsTab import Tab3 as GuestsTab
from Tabs.MainTab import Tab1 as MainTab
from Tabs.MembersTab import Tab2 as MembersTab


CSV_FILE_MEMBERS =Path(__file__).resolve().parent.parent/"Data"/"members.csv"
CSV_FILE_GUESTS = Path(__file__).resolve().parent.parent/"Data"/"guests.csv"
CSV_FILE_SPENDING =Path(__file__).resolve().parent.parent/"Data"/"spending.csv"


class Edit_window_class(ctk.CTk):
    
    def __init__(self):
        super().__init__()
        self.title("Event manager")
        self.geometry("730x500")
        self.resizable(False,False)
   
        self.tabedit =ctk.CTkTabview(self)

        self.tabedit.add("Главная")
        self.tabedit.add("Участники")
        self.tabedit.add("Гости")
        self.tabedit.add("Бюджет")

        self.tabedit.pack(fill="both", expand=True, padx=10, pady=(10,0))

        self.widtab1 = MainTab(self.tabedit.tab("Главная"),self.update_status)

        self.widtab2 = MembersTab(self.tabedit.tab("Участники"),CSV_FILE_MEMBERS,fill_rows,form_file_doc,attach_files,self.update_status)

        self.widtab3 = GuestsTab(self.tabedit.tab("Гости"),CSV_FILE_GUESTS,fill_rows,form_file_doc,self.update_status)

        self.widtab4 = BudgetTab(self.tabedit.tab("Бюджет"),CSV_FILE_SPENDING,fill_rows,check_value,self.update_status)


        

        self.FrameStatus = ctk.CTkFrame(self)
        self.FrameStatus.pack(ipady=10)


        self.Progress_sent = ctk.CTkProgressBar(self.FrameStatus,height=20,
                                                progress_color="#2b2b2b",
                                                bg_color="#2b2b2b",
                                                corner_radius=10,
                                                width=300)
        self.Progress_sent.set(1)
        self.Progress_sent.pack()

        self.TextStatus = ctk.CTkLabel(self.FrameStatus ,corner_radius=8, border_width=2)
        self.TextStatus.pack(side="left",padx=(10,5),pady=10)
        
        self.btn_send = ctk.CTkButton(
            self.FrameStatus, text="Разослать всем пользователям", command=lambda: send_emails(self,self.widtab1,self.widtab2,self.widtab3),font=("Arial", 12, "bold"))
        self.btn_send.pack(side="right",padx=(5,10),pady=10)


        
        self.update_status()


    def update_status(self):
        name_met = self.widtab1.get_name().strip()

        members = self.widtab2.get_table_members().tree.get_children()
        guests = self.widtab3.get_table_guests().tree.get_children()

        guests_form = Send_files.text_guest
        members_form = Send_files.text_member

        if not name_met:
            self.TextStatus.configure(text="! Заполни название мероприятия !",fg_color="#912B2B",border_color="#FF0000")
            self.btn_send.configure(state="disabled")
            return
        elif not guests and not members:
            self.TextStatus.configure(text="! Не заполнены списки гостей и участников !",fg_color="#912B2B",border_color="#FF0000")
            self.btn_send.configure(state="disabled")
            return

        
        if (guests and not guests_form) and (members and not members_form):
            print("Нет шаблона гостей!")
            self.TextStatus.configure(text="! Нет шаблона для списков гостей и участников !",fg_color="#91742B",border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        elif members and not members_form:
            self.TextStatus.configure(text="! Нет шаблона для списка участников !",fg_color="#91742B",border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        elif guests and not guests_form:
            self.TextStatus.configure(text="! Нет шаблона для списка гостей !",fg_color="#91742B",border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        
        self.TextStatus.configure(text="Всё готово к отправке",fg_color="#2B913A",border_color="#00FF48")
        self.btn_send.configure(state="normal")

        


    
    def on_close(self):
        self.destroy()


    def load_data_from_csv(self,csv_file):
        if not os.path.exists(csv_file):
            print("Нет CSV файла!")
            return
            # self.create_test_csv(csv_file)

        data = []
        try:
            with open(csv_file, mode="r", encoding="utf-8-sig") as f:
                reader = csv.reader(f, delimiter=";")
                next(reader)  

                for row in reader:
                    if row: 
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


root = Edit_window_class()
root.mainloop()