import customtkinter as ctk
from pathlib import Path

from Table_class import Table
from Edit_window import *
from Actions import *

CSV_FILE_MEETTINGS = Path(__file__).resolve().parent.parent / "Data" / "meetings.csv"

root = ctk.CTk()
root.title("Event manager (Главное окно)")
root.geometry("550x350")

root.grid_columnconfigure(0, weight=0)  
root.grid_columnconfigure(1, weight=2) 
root.grid_columnconfigure(2, weight=0) 
root.grid_rowconfigure(1,weight=1)





def new_met(*args):
    root.withdraw()
    Edit_window_class(root)

def edit():
    pass

tree_of_meetings = Table(root,("name_of_meet", "date", "time"),
                         ("Название мероприятия","Дата мероприятия","Время мероприятия"),
                         (120,110,120),
                         CSV_FILE_MEETTINGS,
                         "Список запланированных мероприятий",
                         new_met)



tree_of_meetings.grid(column=1,row=1,padx=10,pady=5,ipadx=40,sticky="news")

tree_of_meetings.change_theme()

tree_of_meetings.TreeviewSelect(lambda event :fill_rows(root,None,event))


root.mainloop()