import csv
import os
import customtkinter as ctk
from tkinter import messagebox
from tkinter import filedialog
import os
from pathlib import Path

from Table_class import Table
import docx



class Tab2(ctk.CTkFrame):
    def __init__(self, master,file_members,fill_rows_f,form_file_doc_f):
        super().__init__(master)


        self.grid_columnconfigure(0, weight=1)  # Левая колонка (таблица)
        self.grid_columnconfigure(1, weight=2)  # Правая колонка (текст и кнопки)

        # Настраиваем строки правой колонки:
        self.grid_rowconfigure(0, weight=0)  # Метка сверху
        self.grid_rowconfigure(1, weight=1)  # Текстовое поле РАСТЯГИВАЕТСЯ НА ВСЮ ВЫСОТУ
        self.grid_rowconfigure(2, weight=0)  # Кнопка «Загрузить»
        self.grid_rowconfigure(3, weight=0)  # Кнопка «Сохранить»

        # --- ЛЕВАЯ СТОРОНА: Таблица участников ---
        self.tree_of_members = Table(
            self,
            ("name", "email", "role"),
            ("Имя", "Email", "Роль"),
            (140, 160, 80),
            file_members,
            "Список участников",
            fill_rows_f
        )
        # Занимает всю левую колонку (column=0)
        self.tree_of_members.grid(
            column=0, row=0, padx=10, pady=5, sticky="nsew", rowspan=4
        )
        self.tree_of_members.TreeviewSelect(
            lambda event: fill_rows_f(self.master, None, event)
        )

        # --- ПРАВАЯ СТОРОНА (Красная зона): Шаблон и кнопки ---

        # 1. Метка шаблона
        self.label_template = ctk.CTkLabel(
            self, text="Шаблон письма участникам:", font=("Arial", 12, "bold")
        )
        self.label_template.grid(
            column=1, row=0, padx=10, pady=(5, 0), sticky="nw"
        )

        # 2. Поле ввода текста (CTkTextbox)
        self.textbox_template = ctk.CTkTextbox(self, height=200, font=("Arial", 12))
        self.textbox_template.grid(
            column=1, row=1, padx=10, pady=5, sticky="nsew"
        )
        # self.textbox_template.insert("0.0", DEFAULT_MEMBER_TEMPLATE)

        # 3. Кнопка загрузки из файла
        self.btn_load_member = ctk.CTkButton(
            self,
            text="Загрузить из файла",
            command=self.choose_attachment,
            font=("Arial", 11),
        )
        self.btn_load_member.grid(column=1, row=2, pady=5, padx=10, sticky="ew")

        # 4. Кнопка сохранения в файл
        self.btn_save_member = ctk.CTkButton(
            self,
            text="Сохранить шаблон в файл",
            
            font=("Arial", 11),
            fg_color="#2B8C43",
            hover_color="#1E632F",
        )
        self.btn_save_member.grid(column=1, row=3, pady=5, padx=10, sticky="ew")

        

        
#lambda : form_file_doc_f("member")

            # Метка для текстового шаблона
        

    def get_table_members(self):
        return self.tree_of_members


    def choose_attachment(self):
        file_path = filedialog.askopenfilename(
        title="Выберите файл для вложения",
        filetypes=[("Все файлы", "*.*"), ("Документы", "*.txt *.docx *.pdf")],
    )
        if file_path:

            self.current_attachment = file_path

            file_name = os.path.basename(file_path)
            self.label_template.configure(
                text=f"Прикреплен: {file_name}", text_color="#2B8C43"
            )


        try:
        # 1. Читаем текст в зависимости от расширения
            if file_path.lower().endswith(".docx"):
                doc = docx.Document(file_path)
                extracted_text = "\n".join([p.text for p in doc.paragraphs])
            else:
                with open(file_path, "r", encoding="utf-8") as f:
                    extracted_text = f.read()

            # 2. Очищаем CTkTextbox и вставляем прочитанный текст
            self.textbox_template.configure(state="normal")
            self.textbox_template.delete("0.0", "end")
            self.textbox_template.insert("0.0", extracted_text)
            self.textbox_template.configure(state="disabled")

            # 3. Сохраняем путь к файлу для отправки вложений через smtplib
            self.current_attachment = file_path

            # 4. Обновляем метку с именем файла
            file_name = os.path.basename(file_path)
            
            self.label_template.configure(
                text=f"Прикреплен файл: {file_name}", text_color="#2B8C43"
            )

            messagebox.showinfo("Успех", f"Текст из файла '{file_name}' загружен в поле!")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось прочитать файл:\n{e}")


    def get_attachment_path(self):
        return getattr(self, "current_attachment", None)