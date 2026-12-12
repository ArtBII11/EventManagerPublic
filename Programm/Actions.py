import subprocess
import sys
import os
import smtplib
from email.message import EmailMessage
from tkinter import messagebox
from tkinter import filedialog
import docx
import json
from pathlib import Path
import mimetypes
import time, random

from Filling_window import Enter_win
# from Edit_window import Edit_window_class



SETTINGS_FILE =Path(__file__).resolve().parent.parent/".vscode"/"settings.json"
ERROR_FOLDER = Path(__file__).resolve().parent.parent/"Errors"

class Files:
    def __init__(self):
        self.text_guest = "" 
        self.text_member = ""

        self.attached_file_guest = None
        self.types_g = None
        self.name_g = None

        self.attached_file_member = None
        self.types_m = None
        self.name_m = None

Send_files = Files()





def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:

        messagebox.showwarning("Внимание","Не найден файл settings.json")
        return {"email": "", "app_password": ""}
    




def send_emails(window,Tab1,Tab2,Tab3):
    window.Progress_sent.configure(progress_color="#207434")
    window.Progress_sent.set(0)
    window.update()
    
    window.Progress_sent.set(0)
    text_member = Send_files.text_member
    text_guest = Send_files.text_guest

    entry_name = Tab1.get_name()
    entry_time = Tab1.get_time()
    entry_data = Tab1.get_data()

    tree_of_members = Tab2.get_table_members().tree
    tree_of_guest = Tab3.get_table_guests().tree


    all_items_members = tree_of_members.get_children()
    all_items_guests = tree_of_guest.get_children()


    all_errors = []    

    # if not all_items_members:
    #     messagebox.showwarning("Внимание", "Список участников пуст!")
    #     return
    # elif not all_items_guests:
    #     messagebox.showwarning("Внимание", "Список гостей пуст!")
    #     return
    # elif not all_items_guests and not all_items_members:
    #     messagebox.showwarning("Внимание", "Все списки гостей и участников пустые!")
    #     return

    sent_count = 0

    all_items = []

    for item in all_items_members:
        all_items.append((item,"member",tree_of_members))
    for item in all_items_guests:
        all_items.append((item,"guest",tree_of_guest))

    
    for index,(item,role,tree) in enumerate(all_items):
        values = tree.item(item, "values")
        if len(values)<2:
            continue


        user_name = values[0]
        user_email = values[1]

        if role == "member":
            current_text = text_member
            sub_prex = "участник"
        elif role == "guest":
            current_text = text_guest
            sub_prex = "гость"



        settings = load_settings()

        SENDER = settings["email"]
        PASSWORD = settings["app_password"]  
        RECIPIENT = user_email


        custom_text = current_text.format(
            username = user_name,
            meet_name = entry_name,
            meet_time = entry_time,
            meet_date = entry_data

        )
        
        
        # Создание письма


        
        if current_text == None:
            content= f"Здравствуйте, {user_name}! Вы наш {sub_prex} данного мероприятия! \n Дата проведения мероприятия: {entry_data} \n Время начала его: {entry_time}."
        else:
            content = custom_text


        msg = EmailMessage()
        msg["Subject"] = f" Приглашение на мероприятие {entry_name}"
        msg["From"] = SENDER
        msg["To"] = RECIPIENT

        msg.set_content(content)

        if bool(Send_files.attached_file_member):
            msg.add_attachment(
                            Send_files.attached_file_member,
                            maintype=Send_files.types_m[0],
                            subtype=Send_files.types_m[1],
                            filename=Send_files.name_m )
        
        

        try:
            with smtplib.SMTP_SSL("smtp.yandex.ru", 465) as server:
                server.ehlo()
                server.set_debuglevel(1) 
                server.login(SENDER, PASSWORD)
                server.send_message(msg)
                time.sleep(random.uniform(2, 5))

            print(f"Письмо для {user_name} успешно отправлено!")
            sent_count += 1  
            
        except Exception as error:
            print(f"Произошла ошибка при отправке на {user_email}: {error}")
            all_errors.append((user_email,error))

        
        window.Progress_sent.set((index+1)/len(all_items))
        window.update()
        time.sleep(0.1)

    if len(all_errors) > 0:
        answer = messagebox.askyesno(
            "Ошибка","Произошли ошибки при отправке \n Открыть log ошибок?")
        if answer:
            error_path = ERROR_FOLDER / "send_errors.txt"
            with open(error_path, "w", encoding="utf-8") as f:
                for email, error in all_errors:
                    f.write(f"{email}: {error}\n")
            open_file(error_path)
        window.Progress_sent.configure(progress_color="#2b2b2b")
        
    if sent_count > 0:
        messagebox.showinfo(
            "Рассылка завершена",
            f"Успешно отправлено писем: {sent_count}.",)
        window.Progress_sent.configure(progress_color="#2b2b2b")


def open_file(path):
    if sys.platform == "win32":
        os.startfile(path)
    elif sys.platform == "darwin": # macOS
        subprocess.call(["open", path])
    else: # Linux
        subprocess.call(["xdg-open", path])


def attach_files(button):

    file_formats = [
             ("Все файлы" ,"*.*")
         ]
    
    file_path = filedialog.askopenfilename(
        title="Выберите файл для прикрепления",
        filetypes=file_formats
        )
    if file_path:
        name = os.path.basename(file_path)
        Send_files.name_m = name

        ctype, encoding = mimetypes.guess_type(file_path)
        if ctype is None or encoding is not None:
            ctype = 'application/octet-stream' 
        types = ctype.split('/', 1)
        Send_files.types_m = types
        print(Send_files.types_m)

        with open(file_path, 'rb') as fp: # Открываем файл и сохраням его в бинарном виде для отправки!!1
            file_data = fp.read()
            Send_files.attached_file_member = file_data # Куда мы сохраняем
        button.configure(text=f"Файл {name} прикреплён")

    


def form_file_doc(id_button,action=None,button=None):

    

    file_formats = [
         ("Документы (*.txt, *.docx)", "*.txt *.docx"),
         ("Текстовые файлы (*.txt)", "*.txt"),
        ("Документы Word (*.docx)", "*.docx"),
     ]

    file_path = filedialog.askopenfilename(
        title="Выберите файл для шаблона",
        filetypes=file_formats
     )

    if file_path:
            
            other, extension = os.path.splitext(file_path.lower())

            try:

                if extension == ".docx":
                    if id_button == "member":
                        doc = docx.Document(file_path)

                        text_member = "\n".join([paragraph.text for paragraph in doc.paragraphs])
                        Send_files.text_member = text_member 
                    elif id_button == "guest":
                        doc = docx.Document(file_path)

                        text_guest = "\n".join([paragraph.text for paragraph in doc.paragraphs])                    
                        Send_files.text_guest = text_guest

                else:
                    if id_button =="member":
                        with open(file_path, "r", encoding="utf-8") as f:
                            text_member = f.read()
                            Send_files.text_member = text_member 
                    else:
                        with open(file_path, "r", encoding="utf-8") as f:
                            text_guest = f.read()
                            Send_files.text_guest = text_guest

                name=os.path.basename(file_path)
                button.configure(text=f"Шаблон {name} прикреплён")
                             

            except Exception as e:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось прочитать файл \n Ошибка: {e}",
                )
    if action:
        print("ДААА")
        action()


def fill_rows(window,tree_class=None,event=None):
            if event == None:
                print(tree_class)
                tree = tree_class

                win = Enter_win(window,tree,"Создание")
                window.wait_window(win)

                if win.result:
                    tree_class.create_row(win.result) 
                return


            else:  
                tree_w = event.widget
                selected = tree_w.selection()
                if selected:
                    clicked_id = selected[0]

                    row_info = tree_w.item(clicked_id)
                    row_values = row_info["values"]

                    win = Enter_win(window,tree_class,"Изменение",row_values)
                    window.wait_window(win)

                    if win.result:
                        tree_w.master.save_row(win.result,clicked_id)
                else:
                    return


def check_value(window,*args):
        try:


            
            limit = window.budget1_var.get().strip()
            limit = float(limit)

            all_data_spending = window.tree_of_spending.tree.get_children()


            spend = limit

            for i in range(0,len(all_data_spending)):
                fh = all_data_spending[i]

                values = window.tree_of_spending.tree.item(fh)["values"]
                price = values[1]
                
                spend -= float(price) 
            


            


            if limit == 0:
                window.lable_budget.configure(text="Введи бюджет больше нуля")
                window.ProgressBar_budget.configure(progress_color="#FCFDFB",fg_color="#8A8A8A")

            elif spend<0 :
                window.lable_budget.configure(text=f"Не хватает {round(abs(spend))} денег ")
                window.ProgressBar_budget.set(round(limit/(limit-spend),3))
                window.ProgressBar_budget.configure(progress_color="#42B32C",fg_color="#872222")
            elif spend>0:
                window.lable_budget.configure(text=f"В запасе на {round(spend)} денег ")
                window.ProgressBar_budget.set(round((limit-spend)/limit,3))
                window.ProgressBar_budget.configure(progress_color="#42B32C",fg_color="#2F821E")

            elif spend==0:
                        window.lable_budget.configure(text=f"Тютелька в тютельку!")
                        window.ProgressBar_budget.set(round(abs((limit-spend)/limit),3))
            
                
                
                
        except ValueError:
            if limit == "":
                window.lable_budget.configure(text="Вводите цифры, пожалуйста.")
            else:
                window.lable_budget.configure(text="Вы вводите не цифры!")
            window.ProgressBar_budget.configure(progress_color="#FCFDFB",fg_color="#8A8A8A")