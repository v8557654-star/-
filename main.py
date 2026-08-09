import customtkinter as ctk
from tkinter import filedialog, messagebox
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors
import os
import datetime

# Настройки темы
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Light", "Dark"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class WelcomeMenu(ctk.CTkFrame):
    """Красивое стартовое меню"""
    def __init__(self, master, on_create_new, on_open_file):
        super().__init__(master)
        self.on_create_new = on_create_new
        self.on_open_file = on_open_file
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Центральный контейнер
        self.center_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.center_frame.grid(row=0, column=0, sticky="nsew")
        self.center_frame.grid_columnconfigure(0, weight=1)
        
        # Логотип / Заголовок
        self.title_label = ctk.CTkLabel(
            self.center_frame, 
            text="OpenPDF Studio", 
            font=ctk.CTkFont(size=40, weight="bold")
        )
        self.title_label.grid(row=0, column=0, pady=(100, 10))
        
        self.subtitle_label = ctk.CTkLabel(
            self.center_frame, 
            text="Профессиональное создание и редактирование PDF", 
            font=ctk.CTkFont(size=16),
            text_color="gray"
        )
        self.subtitle_label.grid(row=1, column=0, pady=(0, 50))
        
        # Кнопки действий
        self.btn_new = ctk.CTkButton(
            self.center_frame,
            text="➕ Создать новый документ",
            font=ctk.CTkFont(size=18),
            height=50,
            width=300,
            command=self.on_create_new,
            fg_color="#2CC985",
            hover_color="#25A86E"
        )
        self.btn_new.grid(row=2, column=0, pady=15)
        
        self.btn_open = ctk.CTkButton(
            self.center_frame,
            text="📂 Открыть существующий",
            font=ctk.CTkFont(size=18),
            height=50,
            width=300,
            command=self.on_open_file,
            fg_color="#3B8ED0",
            hover_color="#2F75A8"
        )
        self.btn_open.grid(row=3, column=0, pady=15)
        
        # Недавние файлы (заглушка)
        self.recent_label = ctk.CTkLabel(
            self.center_frame,
            text="Недавние документы",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="gray"
        )
        self.recent_label.grid(row=4, column=0, pady=(40, 10))
        
        self.recent_files = [
            "Отчет_2024.pdf",
            "Презентация.pdf",
            "Договор_шаблон.pdf"
        ]
        
        for i, filename in enumerate(self.recent_files):
            btn = ctk.CTkButton(
                self.center_frame,
                text=f"📄 {filename}",
                font=ctk.CTkFont(size=14),
                height=35,
                width=300,
                fg_color="transparent",
                border_width=1,
                text_color=("gray10", "gray90"),
                command=lambda f=filename: self.on_recent_click(f)
            )
            btn.grid(row=5+i, column=0, pady=5)

    def on_recent_click(self, filename):
        messagebox.showinfo("Инфо", f"Открытие файла: {filename}\n(Демо-режим)")


class PDFEditorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Настройки окна
        self.title("OpenPDF Studio - Профессиональный редактор")
        self.geometry("1200x800")
        
        # Контейнер для переключения между меню и редактором
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True)
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid_rowconfigure(0, weight=1)

        # Переменные для хранения данных
        self.elements = []  # Список элементов для PDF (текст, картинки)
        self.current_file_path = None
        
        # Показываем приветственное меню
        self.show_welcome_menu()

    def show_welcome_menu(self):
        """Показать приветственное меню"""
        # Очищаем контейнер
        for widget in self.container.winfo_children():
            widget.destroy()
        
        # Создаем и отображаем меню
        self.menu = WelcomeMenu(
            self.container,
            on_create_new=self.start_new_document,
            on_open_file=self.open_existing_file
        )
        self.menu.grid(row=0, column=0, sticky="nsew")

    def start_new_document(self):
        """Запуск нового документа - показываем редактор"""
        for widget in self.container.winfo_children():
            widget.destroy()
        self.setup_editor_interface()

    def open_existing_file(self):
        """Открытие существующего файла (заглушка)"""
        file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        if file_path:
            messagebox.showinfo("Инфо", f"Файл выбран: {file_path}\n(Функционал импорта в разработке)")
            # Можно добавить логику загрузки существующего PDF

    def setup_editor_interface(self):
        """Настройка интерфейса редактора"""
        # Сетка для редактора
        self.container.grid_columnconfigure(1, weight=1)
        self.container.grid_rowconfigure(0, weight=1)

        # --- ЛЕВАЯ ПАНЕЛЬ (ИНСТРУМЕНТЫ) ---
        self.sidebar_frame = ctk.CTkFrame(self.container, width=220, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(10, weight=1)

        # Логотип в сайдбаре
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame, 
            text="📄 OpenPDF", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Разделитель
        sep1 = ctk.CTkFrame(self.sidebar_frame, height=2, fg_color="gray")
        sep1.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="ew")

        # Кнопки инструментов
        self.btn_add_text = ctk.CTkButton(
            self.sidebar_frame, 
            text="✏️ Добавить текст", 
            command=self.add_text_element,
            height=40
        )
        self.btn_add_text.grid(row=2, column=0, padx=20, pady=8)

        self.btn_add_image = ctk.CTkButton(
            self.sidebar_frame, 
            text="🖼️ Добавить изображение", 
            command=self.add_image_element,
            height=40
        )
        self.btn_add_image.grid(row=3, column=0, padx=20, pady=8)

        self.btn_add_shape = ctk.CTkButton(
            self.sidebar_frame, 
            text="⬜ Добавить фигуру", 
            command=lambda: messagebox.showinfo("Скоро", "Функция в разработке"),
            height=40,
            state="disabled"
        )
        self.btn_add_shape.grid(row=4, column=0, padx=20, pady=8)

        # Разделитель
        sep2 = ctk.CTkFrame(self.sidebar_frame, height=2, fg_color="gray")
        sep2.grid(row=5, column=0, padx=20, pady=(15, 15), sticky="ew")

        self.btn_clear = ctk.CTkButton(
            self.sidebar_frame, 
            text="🗑️ Очистить все", 
            command=self.clear_canvas, 
            fg_color="#D32F2F",
            hover_color="#B71C1C",
            height=40
        )
        self.btn_clear.grid(row=6, column=0, padx=20, pady=8)

        # Разделитель
        sep3 = ctk.CTkFrame(self.sidebar_frame, height=2, fg_color="gray")
        sep3.grid(row=7, column=0, padx=20, pady=(15, 15), sticky="ew")

        # Настройки темы
        self.appearance_mode_label = ctk.CTkLabel(
            self.sidebar_frame, 
            text="🎨 Тема:", 
            anchor="w",
            font=ctk.CTkFont(size=14)
        )
        self.appearance_mode_label.grid(row=8, column=0, padx=20, pady=(10, 5))
        
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(
            self.sidebar_frame, 
            values=["Light", "Dark", "System"],
            command=self.change_appearance_mode_event
        )
        self.appearance_mode_optionemenu.grid(row=9, column=0, padx=20, pady=(0, 20))

        # Кнопка "Назад в меню"
        self.btn_back = ctk.CTkButton(
            self.sidebar_frame, 
            text="🏠 В главное меню", 
            command=self.show_welcome_menu,
            fg_color="transparent",
            border_width=2,
            height=35
        )
        self.btn_back.grid(row=10, column=0, padx=20, pady=(0, 20), sticky="s")

        # Кнопка файла
        self.btn_save = ctk.CTkButton(
            self.sidebar_frame, 
            text="💾 Сохранить PDF", 
            command=self.save_pdf, 
            fg_color="#2CC985",
            hover_color="#25A86E",
            height=45,
            font=ctk.CTkFont(size=15, weight="bold")
        )
        self.btn_save.grid(row=11, column=0, padx=20, pady=20)

        # --- ЦЕНТРАЛЬНАЯ ОБЛАСТЬ (ХОЛСТ/ПРЕВЬЮ) ---
        self.main_frame = ctk.CTkScrollableFrame(self.container, label_text="📄 Рабочая область (A4)")
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        # Имитация листа A4
        self.canvas_frame = ctk.CTkFrame(self.main_frame, width=595, height=842, fg_color="white")
        self.canvas_frame.pack(pady=20)
        
        self.info_label = ctk.CTkLabel(
            self.canvas_frame, 
            text="📝 Здесь будет ваш PDF документ\n\nИспользуйте кнопки слева для добавления элементов", 
            text_color="gray",
            justify="center"
        )
        self.info_label.place(relx=0.5, rely=0.5, anchor="center")

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def add_text_element(self):
        # Диалог ввода текста
        dialog = ctk.CTkToplevel(self)
        dialog.title("Добавить текст")
        dialog.geometry("400x300")
        dialog.attributes('-topmost', True)

        ctk.CTkLabel(dialog, text="Текст:").pack(pady=10)
        text_entry = ctk.CTkTextbox(dialog, width=300, height=100)
        text_entry.pack(pady=10)

        ctk.CTkLabel(dialog, text="Координата X (0-550):").pack()
        x_entry = ctk.CTkEntry(dialog)
        x_entry.insert(0, "50")
        x_entry.pack()

        ctk.CTkLabel(dialog, text="Координата Y (0-800, сверху вниз):").pack()
        y_entry = ctk.CTkEntry(dialog)
        y_entry.insert(0, "750")
        y_entry.pack()

        def confirm():
            try:
                content = text_entry.get("1.0", "end-1c")
                x = int(x_entry.get())
                y = int(y_entry.get())
                if content.strip():
                    self.elements.append({'type': 'text', 'content': content, 'x': x, 'y': y})
                    self.update_preview()
                    dialog.destroy()
            except ValueError:
                messagebox.showerror("Ошибка", "Координаты должны быть числами")

        ctk.CTkButton(dialog, text="OK", command=confirm).pack(pady=20)

    def add_image_element(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
        if file_path:
            # Сохраняем путь, реальный рендеринг будет при сохранении
            # Для превью можно было бы использовать PIL, но упростим для стабильности
            dialog = ctk.CTkToplevel(self)
            dialog.title("Позиция изображения")
            dialog.geometry("300x200")
            dialog.attributes('-topmost', True)

            ctk.CTkLabel(dialog, text="Координата X:").pack(pady=5)
            x_entry = ctk.CTkEntry(dialog)
            x_entry.insert(0, "50")
            x_entry.pack()

            ctk.CTkLabel(dialog, text="Координата Y:").pack(pady=5)
            y_entry = ctk.CTkEntry(dialog)
            y_entry.insert(0, "750")
            y_entry.pack()
            
            ctk.CTkLabel(dialog, text="Ширина:").pack(pady=5)
            w_entry = ctk.CTkEntry(dialog)
            w_entry.insert(0, "200")
            w_entry.pack()

            def confirm():
                try:
                    x = int(x_entry.get())
                    y = int(y_entry.get())
                    w = int(w_entry.get())
                    self.elements.append({'type': 'image', 'path': file_path, 'x': x, 'y': y, 'width': w})
                    self.update_preview()
                    dialog.destroy()
                except ValueError:
                    messagebox.showerror("Ошибка", "Неверные данные")

            ctk.CTkButton(dialog, text="OK", command=confirm).pack(pady=20)

    def update_preview(self):
        # Очистка предыдущего превью (визуальная имитация)
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()
        
        if not self.elements:
            self.info_label = ctk.CTkLabel(self.canvas_frame, text="Здесь будет ваш PDF документ", text_color="gray")
            self.info_label.place(relx=0.5, rely=0.5, anchor="center")
            return

        # Отображение списка добавленных элементов текстом на холсте (упрощенно)
        y_pos = 20
        for i, el in enumerate(self.elements):
            if el['type'] == 'text':
                txt = f"T[{i}]: {el['content'][:20]}... at ({el['x']}, {el['y']})"
            else:
                txt = f"I[{i}]: Image at ({el['x']}, {el['y']})"
            
            lbl = ctk.CTkLabel(self.canvas_frame, text=txt, anchor="w", text_color="black")
            lbl.place(x=10, y=y_pos)
            y_pos += 30

    def clear_canvas(self):
        if messagebox.askyesno("Подтверждение", "Удалить все элементы?"):
            self.elements = []
            self.update_preview()

    def save_pdf(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
        if not file_path:
            return

        try:
            c = canvas.Canvas(file_path, pagesize=A4)
            width, height = A4

            # Рисуем элементы
            for el in self.elements:
                if el['type'] == 'text':
                    # ReportLab координаты: (0,0) снизу слева. 
                    # В нашем интерфейсе мы считали сверху. Конвертируем.
                    # Y_reportlab = Height - Y_interface
                    y_rl = height - el['y']
                    c.drawString(el['x'], y_rl, el['content'])
                
                elif el['type'] == 'image':
                    y_rl = height - el['y'] - el['width'] # Примерная коррекция
                    try:
                        img = ImageReader(el['path'])
                        # Сохраняем пропорции или растягиваем (здесь просто ширина)
                        c.drawImage(img, el['x'], y_rl, width=el['width'], preserveAspectRatio=True)
                    except Exception as e:
                        print(f"Ошибка изображения: {e}")

            c.save()
            messagebox.showinfo("Успех", f"Файл успешно сохранен:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

if __name__ == "__main__":
    app = PDFEditorApp()
    app.mainloop()
