import csv
import os
import customtkinter as ctk
from tkinter import messagebox
import os
from pathlib import Path

from Table_class import Table
from Filling_window import Enter_win
from Actions import *

from Tabs.BudgetTab import Tab4 as BudgetTab
from Tabs.GuestsTab import Tab3 as GuestsTab
from Tabs.MainTab import Tab1 as MainTab
from Tabs.MembersTab import Tab2 as MembersTab

#BASE_DIR = Path(sys.executable).parent
BASE_DIR=Path(__file__).resolve().parent.parent 
CSV_FILE_MEMBERS =BASE_DIR / "Data" / "members.csv"
CSV_FILE_GUESTS = BASE_DIR / "Data" / "guests.csv"
CSV_FILE_SPENDING =BASE_DIR / "Data" / "spending.csv"

if not os.path.exists(BASE_DIR/ "Data"):
    os.makedirs(BASE_DIR/ "Data")

def create_csv(path,headers):
    if not os.path.exists(path):
        with open (path,"w",encoding="utf-8-sig",newline="") as csv_file:
            writer = csv.writer(csv_file,delimiter=";")
            writer.writerow(headers)

create_csv(CSV_FILE_MEMBERS,("name", "email","role"))
create_csv(CSV_FILE_GUESTS,("name", "email"))
create_csv(CSV_FILE_SPENDING,("name","cost","ry"))


class Edit_window_class(ctk.CTk):#Теперь тут Edit главный
    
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

        self.widtab2 = MembersTab(self.tabedit.tab("Участники"),CSV_FILE_MEMBERS,fill_rows,form_file_doc,attach_files,self.update_status,self.remove_)

        self.widtab3 = GuestsTab(self.tabedit.tab("Гости"),CSV_FILE_GUESTS,fill_rows,form_file_doc,self.update_status)

        self.widtab4 = BudgetTab(self.tabedit.tab("Бюджет"),CSV_FILE_SPENDING,fill_rows,check_value,self.update_status)


        

        self.FrameStatus = ctk.CTkFrame(self)
        self.FrameStatus.pack(ipady=10)


        self.Progress_sent = ctk.CTkProgressBar(self.FrameStatus,height=20,
                                                progress_color=("#e0e0e0","#2b2b2b"),
                                                bg_color=("#e0e0e0","#2b2b2b"),
                                                corner_radius=10,
                                                width=300)
        self.Progress_sent.set(1)
        self.Progress_sent.pack()

        self.TextStatus = ctk.CTkLabel(self.FrameStatus ,corner_radius=8, border_width=2)
        self.TextStatus.pack(side="left",padx=(10,5),pady=10)

        self.btn_send = ctk.CTkButton(
            self.FrameStatus, text="Разослать всем пользователям", command=lambda: send_emails(self,self.widtab1,self.widtab2,self.widtab3,self.widtab4),font=("Arial", 12, "bold"))
        self.btn_send.pack(side="right",padx=(5,10),pady=10)


        
        self.update_status()


    def update_status(self):
        name_met = self.widtab1.get_name().strip()

        members = self.widtab2.get_table_members().tree.get_children()
        guests = self.widtab3.get_table_guests().tree.get_children()

        guests_form = Send_files.text_guest
        members_form = Send_files.text_member

        if not name_met:
            self.TextStatus.configure(text="! Заполни название мероприятия !",fg_color=("#C81E1E","#912B2B"),border_color="#FF0000")
            self.btn_send.configure(state="disabled")
            return
        elif not guests and not members:
            self.TextStatus.configure(text="! Не заполнены списки гостей и участников !",fg_color=("#C81E1E","#912B2B"),border_color="#FF0000")
            self.btn_send.configure(state="disabled")
            return

        
        if (guests and not guests_form) and (members and not members_form):
            self.TextStatus.configure(text="! Нет шаблона для списков гостей и участников !",fg_color=("#D6A018","#91742B"),border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        elif members and not members_form:
            self.TextStatus.configure(text="! Нет шаблона для списка участников !",fg_color=("#D6A018","#91742B"),border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        elif guests and not guests_form:
            self.TextStatus.configure(text="! Нет шаблона для списка гостей !",fg_color=("#D6A018","#91742B"),border_color="#FFC800")
            self.btn_send.configure(state="normal")
            return
        
        self.TextStatus.configure(text="Всё готово к отправке",fg_color=("#1BCA35","#2B913A"),border_color="#00FF48")
        self.btn_send.configure(state="normal")

        


    
    def on_close(self):
        self.destroy()


    def load_data_from_csv(self,csv_file):
        if not os.path.exists(csv_file):
            return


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

root = Edit_window_class()
root.mainloop()