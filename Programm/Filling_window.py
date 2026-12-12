import customtkinter as ctk
from tkinter import messagebox
class Enter_win(ctk.CTkToplevel):
    #,clicked_id
    #,on_save=None
    #self.clicked_id=clicked_id
    #self.on_save = on_save
    def __init__(self,master,tree,text,data=None):
            
            super().__init__(master)
            
            self.title(f"Event manager ({text})")
            
            self.tree_class = tree
            self.tree = self.tree_class.tree
            

            win_width = 500
            win_height = 200

            x = master.winfo_rootx() + (master.winfo_width() // 2) - (win_width // 2)
            y = master.winfo_rooty() + (master.winfo_height() // 2) - (win_height // 2)

            self.geometry(f"{win_width}x{win_height}+{x}+{y}")
            self.resizable(False,False)

            self.transient(master)
            self.grab_set()

            self.result = None

            self.columns = self.tree["columns"]
            headers = []
            for i in self.columns:
                col = self.tree.heading(i,"text")
                headers.append(col)
            
            self.headers = headers
            self.data = data

            frame_entry = ctk.CTkFrame(self)

            self.grid_columnconfigure(0, weight=0)  
            self.grid_columnconfigure(1, weight=2) 
            self.grid_columnconfigure(2, weight=0)
            self.grid_rowconfigure(0, weight=1)
            self.grid_rowconfigure(1, weight=1)
            self.grid_rowconfigure(2, weight=1)

            frame_entry.grid(column=1,row=1)

            # frame_entry.grid_columnconfigure(0, weight=1) 
            # frame_entry.grid_columnconfigure(1, weight=1) 
            # frame_entry.grid_columnconfigure(2, weight=1) 
            # frame_entry.grid_rowconfigure(0,weight=1) 
            # frame_entry.grid_rowconfigure(1,weight=1) 
            # frame_entry.grid_rowconfigure(2,weight=1) 
            # frame_entry.grid_rowconfigure(3,weight=1) 
            # frame_entry.grid_rowconfigure(4,weight=1) 

            self.entries = []

            for i,head in enumerate(headers):

                

                entry = ctk.CTkEntry(frame_entry,placeholder_text=head)
                lable = ctk.CTkLabel(frame_entry,text=head)
                if i >= 3:
                    
                    lable.grid(column = i-3, row = 2)
                    entry.grid(column = i-3,row = 3)

                else:
                    lable.grid(column = i, row = 0)
                    entry.grid(column = i ,row = 1)
                
                if data:
                    entry.insert(0,str(data[i]))

                self.entries.append(entry)

            self.button = ctk.CTkButton(self,text="Сохранить",command=self.save)
            self.button.grid(column=1,row=2)

            self.Text_Lable = ctk.CTkLabel(self,text=f"Редактируется строка из таблицы {self.tree_class.text}")
            self.Text_Lable.grid(column=1,row=0)
            

    def save(self):

        values = []
        for i in self.entries:
            values.append(i.get())

        if not values[0].strip():
            messagebox.showerror("Ошибка","Не может первое поле быть пустым!",parent=self)
            return

        for i, head in enumerate(self.headers):
            val = values[i].strip()
            head_lower = head.lower()
            print(head_lower)

            if head_lower=="стоимость траты":
                 if val:
                    try:
                        float(val)
                    except ValueError:
                        messagebox.showerror(
                        "Ошибка ввода",f"В поле '{head}' разрешено вводить только числа!",parent=self)
                        return  # Прерываем сохранение, окно не закроется

            if head_lower == "email":
                if val:
                    allowed_domains = ("gmail.com", "yandex.ru", "mail.ru")
                    if "@" not in val or not val.endswith(allowed_domains):
                        domains_str = ", ".join(allowed_domains)
                        messagebox.showerror("Ошибка ввода",f"Поле '{head}' должно содержать '@' и оканчиваться на один из доменов: {domains_str}",parent=self,)
                        return

        
        

        self.result = values
        self.destroy()
        



