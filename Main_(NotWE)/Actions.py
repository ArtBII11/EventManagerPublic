import os
import smtplib
from email.message import EmailMessage
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from tkinter import filedialog
import os
import docx
import json
from pathlib import Path

text_guest = ""
text_member = ""

SETTINGS_FILE = "settings.json"

def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:

        messagebox.showwarning("Внимание","Не найден файл settings.json")
        return {"email": "", "app_password": ""}
    



def send_emails(window):
    global text_member
    global text_guest

    entry_name = window.entry_name
    entry_time = window.entry_time
    entry_data = window.entry_data

    tree_of_members = window.tree_of_members.tree
    tree_of_guest = window.tree_of_guests.tree


    all_items_members = tree_of_members.get_children()
    all_items_guests = tree_of_guest.get_children()


    all_errors = []    

    if not all_items_members:
        messagebox.showwarning("Внимание", "Список участникоы пуст!")
        return
    elif not all_items_guests:
        messagebox.showwarning("Внимание", "Список гостей пуст!")
        return
    elif not all_items_guests and not all_items_members:
        messagebox.showwarning("Внимание", "Все списки гостей и участников пустые.")
        return

    sent_count = 0

    all_items = []

    for item in all_items_members:
        all_items.append((item,"member",tree_of_members))
    for item in all_items_guests:
            all_items.append((item,"guest",tree_of_guest))

    for item,role,tree in all_items:

        values = tree.item(item, "values")
        if len(values)<2:
            continue

        user_name = values[0]
        user_email = values[1]

    if not all_items_members:
        messagebox.showwarning("Внимание", "Список участникоы пуст!")
        return
    elif not all_items_guests:
        messagebox.showwarning("Внимание", "Список гостей пуст!")
        return
    elif not all_items_guests and not all_items_members:
        messagebox.showwarning("Внимание", "Все списки гостей и участников пустые. Ты тупой?")
        return

    sent_count = 0

    all_items = []

    for item in all_items_members:
        all_items.append((item,"member",tree_of_members))
    for item in all_items_guests:
            all_items.append((item,"guest",tree_of_guest))


    for item,role,tree in all_items:
        values = tree.item(item, "values")
        if len(values)<3:
            continue


        user_name = values[1]
        user_email = values[2]

        if role == "member":
            current_text = text_member
            sub_prex = "участник"
        elif role == "guest":
            current_text = text_guest
            sub_prex = "гость"

        # print(f"Отправка на {user_email}: Hello, {user_name}!")


        settings = load_settings()

        SENDER = settings["email"]
        PASSWORD = settings["app_password"]  
        RECIPIENT = user_email


        # custom_text = current_text.format(
        #     username = user_name,
        #     meet_name = entry_name.get(),
        #     meet_time = entry_time.get(),
        #     meet_date = entry_data.get()
        # )
        
        
        # Создание письма


        
        if current_text == "":
            content= f"Здравствуйте, {user_name}! Вы наш {sub_prex} данного мероприятия! \n Дата проведения мероприятия: {entry_data.get()} \n Время начала его: {entry_time.get()}."
        else:
            content = current_text


        msg = EmailMessage()
        msg["Subject"] = f" Приглашение на мероприятие {entry_name.get()}"
        msg["From"] = SENDER
        msg["To"] = RECIPIENT

        
        
        msg.set_content(content)

        try:
            with smtplib.SMTP_SSL("smtp.yandex.ru", 465) as server:
                server.set_debuglevel(1) 
                server.login(SENDER, PASSWORD)
                server.send_message(msg)

            print(f"Письмо для {user_name} успешно отправлено!")
            sent_count += 1  
            
        except Exception as error:
            print(f"Произошла ошибка при отправке на {user_email}: {error}")
            all_errors.append((user_email,error))

    if len(all_errors) > 0:
        answer = messagebox.askyesno(
            "Ошибка","Произошли ошибки при отправке \n Открыть log ошибок?")
        if answer:
            print(all_errors)
        
    if sent_count > 0:
        messagebox.showinfo(
            "Рассылка завершена",
            f"Успешно отправлено писем: {sent_count}.",)






def attach_file_doc(id_button):
    global text_guest
    global text_member

    file_formats = [
         ("Документы (*.txt, *.docx)", "*.txt *.docx"),
         ("Текстовые файлы (*.txt)", "*.txt"),
        ("Документы Word (*.docx)", "*.docx"),
     ]

    file_path = filedialog.askopenfilename(
        title="Выберите файл для прикрепления",
        filetypes=file_formats,
     )

    if file_path:
            
            _, extension = os.path.splitext(file_path.lower())

            try:

                if extension == ".docx":
                    if id_button == "member":
                        doc = docx.Document(file_path)

                        text_member = "\n".join([paragraph.text for paragraph in doc.paragraphs])
                    elif id_button == "guest":
                        doc = docx.Document(file_path)

                        text_guest = "\n".join([paragraph.text for paragraph in doc.paragraphs])                    


                else:
                    if id_button =="member":
                        with open(file_path, "r", encoding="utf-8") as f:
                            text_member = f.read()
                    else:
                        with open(file_path, "r", encoding="utf-8") as f:
                            text_guest = f.read()

            
                if text_member.strip() and id_button == "member":
                    messagebox.showinfo(
                        "Успех", f"Файл прочитан! Найдено {len(text_member)} символов."
                    )
                elif text_guest.strip() and id_button == "guest":
                    messagebox.showinfo(
                        "Успех", f"Файл прочитан! Найдено {len(text_guest)} символов."
                    )
                else:
                    messagebox.showwarning(
                        "Внимание", "Файл открыт, но текста внутри не обнаружено."
                    )                

            except Exception as e:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось прочитать файл. Возможно, он открыт в другой программе.\nОшибка: {e}",
                )