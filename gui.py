import customtkinter as ctk
from tkinter import filedialog
import os


class AIStudyAssistant:

    def __init__(self, root):
        self.current_summary = ""
        self.current_pdf_text = ""
        self.root = root
        self.language = "en"
        self.theme = "dark"
        self.current_page = "Dashboard"
        self.pdf_path = ""

        # Window settings
        self.root.title("AI Study Assistant")
        self.root.geometry("1200x750")
        self.root.minsize(950, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.create_layout()
        self.update_page()
    
    def show_summarizer_page(self):

      if self.language == "en":
        title = "AI Lecture Summarizer"
        button_text = "Generate Summary"
        save_text = "Save Summary"
        placeholder = "Your summary will appear here..."
      else:
        title = "تلخيص المحاضرات بالذكاء الاصطناعي"
        button_text = "إنشاء الملخص"
        save_text = "حفظ الملخص"
        placeholder = "سيظهر الملخص هنا..."

      ctk.CTkLabel(
        self.content,
        text=title,
        font=("Arial", 23, "bold")
    ).pack(pady=20)

      self.summary_box = ctk.CTkTextbox(
        self.content,
        height=350,
        font=("Arial", 14),
        wrap="word"
    )

      self.summary_box.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )

      self.summary_box.insert("1.0", placeholder)

      buttons_frame = ctk.CTkFrame(
        self.content,
        fg_color="transparent"
    )

      buttons_frame.pack(pady=15)

      ctk.CTkButton(
        buttons_frame,
        text=button_text,
        width=170,
        height=40,
        command=self.summarize_current_pdf
    ).pack(side="left", padx=10)

      ctk.CTkButton(
        buttons_frame,
        text=save_text,
        width=150,
        height=40,
        command=self.save_gui_summary
    ).pack(side="left", padx=10)


    def summarize_current_pdf(self):

       if not self.current_pdf_text.strip():

        self.summary_box.delete("1.0", "end")
        self.summary_box.insert(
            "1.0",
            "Please load a PDF first."
        )
        return

       self.summary_box.delete("1.0", "end")
       self.summary_box.insert(
        "1.0",
        "AI is summarizing your lecture..."
    )

       self.root.update_idletasks()

       try:

        import mani
        print("MANI FILE:", mani.__file__)
        print("QUIZ FUNCTION:", mani.generate_quiz.__code__.co_firstlineno)

        cleaned_text = mani.clean_text(
            self.current_pdf_text
        )

        summary = mani.summarize_text(cleaned_text)

        self.summary_box.delete("1.0", "end")
        self.summary_box.insert("1.0", summary)

        self.current_summary = summary

       except Exception as error:

        self.summary_box.delete("1.0", "end")
        self.summary_box.insert(
            "1.0",
            f"Summarization Error:\n{error}"
        )


    def save_gui_summary(self):

      summary = self.summary_box.get("1.0", "end").strip()

      if not summary:
        print("No summary to save!")
        return

      path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")],
        initialfile="lecture_summary.txt"
    )

      if path:
        with open(path, "w", encoding="utf-8") as file:
            file.write(summary)

        print("Summary saved successfully!")
    # ==============================
    # Main Layout
    # ==============================

    def create_layout(self):

        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self.root,
            width=230,
            corner_radius=0
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Main content
        self.main_area = ctk.CTkFrame(
            self.root,
            corner_radius=0,
            fg_color="transparent"
        )

        self.main_area.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20
        )
        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(1, weight=1)

        self.create_sidebar()

        # Header
        self.header = ctk.CTkFrame(
            self.main_area,
            height=65,
            corner_radius=12
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )
        self.header.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=("Arial", 24, "bold")
        )

        self.page_title.grid(
            row=0,
            column=0,
            padx=20,
            pady=15,
            sticky="w"
        )

        # Header controls
        self.language_button = ctk.CTkButton(
            self.header,
            text="العربية",
            width=90,
            command=self.toggle_language
        )
        self.language_button.grid(
            row=0,
            column=1,
            padx=5
        )

        self.theme_button = ctk.CTkButton(
            self.header,
            text="Light Mode",
            width=110,
            command=self.toggle_theme
        )

        self.theme_button.grid(
            row=0,
            column=2,
            padx=15
        )
        # Content frame
        self.content = ctk.CTkFrame(
            self.main_area,
            corner_radius=15
        )

        self.content.grid(
            row=1,
            column=0,
            sticky="nsew"
        )
    # ==============================
    # Sidebar
    # ==============================

    def create_sidebar(self):

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="AI Study\nAssistant",
            font=("Arial", 25, "bold"),
            text_color="#3B8ED0"
        )

        self.logo.pack(pady=(30, 35))

        self.nav_buttons = {}

        pages = [
            "Dashboard",
            "PDF Reader",
            "AI Summarizer",
            "Ask AI",
            "Quiz Generator",
            "Saved Summaries"
        ]
        for page in pages:

            button = ctk.CTkButton(
                self.sidebar,
                text=page,
                height=45,
                corner_radius=8,
                anchor="w",
                font=("Arial", 14),
                command=lambda p=page: self.navigate_page(p)
            )

            button.pack(
                fill="x",
                padx=15,
                pady=6
            )

            self.nav_buttons[page] = button

        self.sidebar_footer = ctk.CTkLabel(
            self.sidebar,
            text="AI Study Assistant\nVersion 1.0",
            font=("Arial", 11),
            text_color="gray"
        )

        self.sidebar_footer.pack(side="bottom", pady=20)
    # ==============================
    # Page Navigation
    # ==============================
    def navigate_page(self, page):
      self.current_page = page

      for name, button in self.nav_buttons.items():
        if name == page:
            button.configure(
                fg_color="#2563EB",
                text_color="white"
            )
        else:
            button.configure(
                fg_color=["#3B8ED0", "#1F6AA5"],
                text_color="white"
            )

      self.update_page()

    def show_ask_ai_page(self, page):
        self.current_page = page

        for name, button in self.nav_buttons.items():

            if name == page:
                button.configure(
                    fg_color="#2563EB",
                    text_color="white"
                )
            else:
                button.configure(
                    fg_color=["#3B8ED0", "#1F6AA5"],
                    text_color="white"
                )

        self.update_page()

    def show_ask_ai_page(self):

      if self.language == "en":
        title = "Ask AI About Your Lecture"
        question_label = "Enter your question:"
        placeholder = "Write your question here..."
        button_text = "Ask AI"
        answer_title = "AI Answer"
      else:
        title = "اسأل الذكاء الاصطناعي عن محاضرتك"
        question_label = "اكتب سؤالك:"
        placeholder = "اكتب سؤالك هنا..."
        button_text = "اسأل الذكاء الاصطناعي"
        answer_title = "إجابة الذكاء الاصطناعي"

      ctk.CTkLabel(
        self.content,
        text=title,
        font=("Arial", 23, "bold")
    ).pack(pady=20)

      ctk.CTkLabel(
        self.content,
        text=question_label,
        font=("Arial", 15)
    ).pack(pady=5)

      self.question_entry = ctk.CTkEntry(
        self.content,
        width=500,
        height=45,
        placeholder_text=placeholder
    )
      self.question_entry.pack(pady=10)

      ctk.CTkButton(
        self.content,
        text=button_text,
        width=170,
        height=40,
        command=self.get_ai_answer
    ).pack(pady=15)

      ctk.CTkLabel(
        self.content,
        text=answer_title,
        font=("Arial", 18, "bold")
    ).pack(pady=10)

      self.answer_box = ctk.CTkTextbox(
        self.content,
        height=250,
        font=("Arial", 14),
        wrap="word"
    )
      self.answer_box.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )
    # ==============================
    # Quiz Generator Page
    # ==============================

    def show_quiz_page(self):

        if self.language == "en":
            title = "AI Quiz Generator"
            description = "Generate a quiz from your lecture PDF"
            button_text = "Generate Quiz"
            info_text = "Load a PDF first to generate a quiz."
        else:
            title = "إنشاء الاختبارات بالذكاء الاصطناعي"
            description = "أنشئ اختباراً من ملف المحاضرة"
            button_text = "إنشاء الاختبار"
            info_text = "يرجى تحميل ملف PDF أولاً لإنشاء الاختبار."

        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Arial", 24, "bold")
        ).pack(pady=(35, 10))

        ctk.CTkLabel(
            self.content,
            text=description,
            font=("Arial", 15),
            text_color="gray"
        ).pack(pady=10)

        ctk.CTkButton(
            self.content,
            text=button_text,
            width=200,
            height=45,
            command=self.start_quiz
        ).pack(pady=20)

        self.quiz_status = ctk.CTkLabel(
            self.content,
            text=info_text,
            font=("Arial", 14),
            text_color="gray"
        )

        self.quiz_status.pack(pady=15)

        self.quiz_frame = ctk.CTkScrollableFrame(
            self.content,
            width=650,
            height=350
        )

        self.quiz_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )
        # ==============================
    # Start Quiz
    # ==============================

    def start_quiz(self):

        # Check if PDF text is available
        if not self.current_pdf_text.strip():
            self.quiz_status.configure(
                text="Please load a PDF first.",
                text_color="red"
            )
            return

        # Import quiz generator
        import mani

        # Show loading message
        self.quiz_status.configure(
            text="Generating quiz...",
            text_color="white"
        )

        self.root.update_idletasks()

        try:
            # Generate questions
            self.quiz_questions = mani.generate_quiz(
                self.current_pdf_text
            )

            # Check generated questions
            if not self.quiz_questions:
                self.quiz_status.configure(
                    text="Not enough lecture text to generate a quiz.",
                    text_color="red"
                )
                return

            # Success message
            self.quiz_status.configure(
                text=f"Quiz generated successfully! Questions: {len(self.quiz_questions)}",
                text_color="green"
            )

            # Display quiz
            self.display_quiz()

        except Exception as error:
            self.quiz_status.configure(
                text=f"Quiz Error: {error}",
                text_color="red"
            )
            print("QUIZ ERROR:", error)


    # ==============================
    # Display Quiz
    # ==============================

    def display_quiz(self):

        for widget in self.quiz_frame.winfo_children():
            widget.destroy()

        self.quiz_answers = {}

        for i, question in enumerate(self.quiz_questions):

            question_number = i + 1

            ctk.CTkLabel(
                self.quiz_frame,
                text=f"Question {question_number}: {question['question']}",
                font=("Arial", 15, "bold"),
                wraplength=600,
                justify="left"
            ).pack(anchor="w", padx=10, pady=10)

            if question["type"] == "MCQ":

                self.quiz_answers[i] = ctk.StringVar(
                    value=""
                )

                for j, option in enumerate(question["options"]):

                    
                    ctk.CTkRadioButton(
                          self.quiz_frame,
                          text=option,
                          variable=self.quiz_answers[i],
                          value=str(j),
                          font=("Arial", 13)
                        ).pack(anchor="w", padx=25, pady=5)
            else:

                self.quiz_answers[i] = ctk.CTkEntry(
                    self.quiz_frame,
                    width=350,
                    height=35,
                    placeholder_text="Your answer..."
                )

                self.quiz_answers[i].pack(
                    anchor="w",
                    padx=25,
                    pady=5
                )

            ctk.CTkLabel(
                self.quiz_frame,
                text="-" * 70,
                text_color="gray"
            ).pack(pady=5)

        self.submit_quiz_button = ctk.CTkButton(
            self.quiz_frame,
            text="Submit Quiz | تسليم الاختبار",
            width=200,
            height=45,
            command=self.submit_quiz
        )

        self.submit_quiz_button.pack(pady=20)
    # ==============================
    # Submit Quiz
    # ==============================

    def submit_quiz(self):

        score = 0
        total = len(self.quiz_questions)

        for i, question in enumerate(self.quiz_questions):

            user_answer = self.quiz_answers[i].get().strip()

            if question["type"] == "MCQ":

                if user_answer != "":
                    if int(user_answer) == question["answer"]:
                        score += 1

            else:

                correct_answer = question["answer"].strip()

                if user_answer.lower() == correct_answer.lower():
                    score += 1

        percentage = (score / total) * 100

        for widget in self.quiz_frame.winfo_children():
            widget.destroy()

        if self.language == "en":

            result_title = "QUIZ RESULTS"
            score_text = f"Your Score: {score}/{total}"
            percentage_text = f"Percentage: {percentage:.1f}%"
            finish_text = "Quiz Completed!"

        else:

            result_title = "نتيجة الاختبار"
            score_text = f"درجتك: {score}/{total}"
            percentage_text = f"النسبة المئوية: {percentage:.1f}%"
            finish_text = "انتهى الاختبار!"

        ctk.CTkLabel(
            self.quiz_frame,
            text=result_title,
            font=("Arial", 25, "bold")
        ).pack(pady=25)

        ctk.CTkLabel(
            self.quiz_frame,
            text=score_text,
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        ctk.CTkLabel(
            self.quiz_frame,
            text=percentage_text,
            font=("Arial", 18)
        ).pack(pady=10)

        ctk.CTkLabel(
            self.quiz_frame,
            text=finish_text,
            font=("Arial", 16),
            text_color="green"
        ).pack(pady=15)
    def get_ai_answer(self):

      question = self.question_entry.get().strip()

      if not question:
        self.answer_box.delete("1.0", "end")
        self.answer_box.insert("1.0", "Please enter a question.")
        return

      if not self.current_pdf_text.strip():
        self.answer_box.delete("1.0", "end")
        self.answer_box.insert("1.0", "Please load a PDF first.")
        return

      self.answer_box.delete("1.0", "end")
      self.answer_box.insert("1.0", "AI is thinking...")
      self.root.update_idletasks()

      try:
        import mani

        answer = mani.ask_question(
            self.current_pdf_text,
            question
        )

        self.answer_box.delete("1.0", "end")
        self.answer_box.insert("1.0", answer)

      except Exception as error:
        self.answer_box.delete("1.0", "end")
        self.answer_box.insert(
            "1.0",
            f"AI Error:\n{error}"
        )
        print("ASK AI ERROR:", error)
    # ==============================
    # Update Page Content
    # ==============================

    def update_page(self):

     for widget in self.content.winfo_children():
        widget.destroy()

     titles = {
        "Dashboard": ("Dashboard", "لوحة التحكم"),
        "PDF Reader": ("PDF Reader", "قارئ ملفات PDF"),
        "AI Summarizer": ("AI Summarizer", "تلخيص المحاضرات"),
        "Ask AI": ("Ask AI", "اسأل الذكاء الاصطناعي"),
        "Quiz Generator": ("Quiz Generator", "إنشاء الاختبارات"),
        "Saved Summaries": ("Saved Summaries", "الملخصات المحفوظة")
    }

     title = titles[self.current_page][
        0 if self.language == "en" else 1
    ]

     self.page_title.configure(text=title)

     if self.current_page == "Dashboard":
        self.show_dashboard()

     elif self.current_page == "PDF Reader":
        self.show_pdf_page()

     elif self.current_page == "AI Summarizer":
        self.show_summarizer_page()

     elif self.current_page == "Ask AI":
        self.show_ask_ai_page()

     elif self.current_page == "Quiz Generator":
        self.show_quiz_page()

     else:
        self.show_placeholder()
    # ==============================
    # Dashboard
    # ==============================

    def show_dashboard(self):

        if self.language == "en":

            welcome = "Welcome to AI Study Assistant"
            description = (
                "Your intelligent assistant for studying "
                "and understanding lectures."
            )

            cards = [
                ("PDF Reader", "Read and extract PDF content"),
                ("AI Summarizer", "Summarize your lectures"),
                ("Ask AI", "Ask questions about your lecture"),
                ("Quiz Generator", "Test your knowledge")
            ]

        else:

            welcome = "مرحباً بك في مساعد الدراسة الذكي"
            description = (
                "مساعدك الذكي لقراءة المحاضرات "
                "وفهمها وتلخيصها."
            )
            cards = [
                ("قارئ PDF", "قراءة واستخراج محتوى الملفات"),
                ("تلخيص المحاضرات", "تلخيص المحاضرات باستخدام AI"),
                ("اسأل AI", "اطرح أسئلة حول محاضرتك"),
                ("إنشاء الاختبارات", "اختبر معلوماتك")
            ]

        ctk.CTkLabel(
            self.content,
            text=welcome,
            font=("Arial", 27, "bold")
        ).pack(pady=(40, 10))

        ctk.CTkLabel(
            self.content,
            text=description,
            font=("Arial", 15),
            text_color="gray"
        ).pack(pady=(0, 30))

        cards_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        cards_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )
        cards_frame.grid_columnconfigure((0, 1), weight=1)

        for i, (title, desc) in enumerate(cards):

            card = ctk.CTkFrame(
                cards_frame,
                corner_radius=15,
                height=150
            )

            card.grid(
                row=i // 2,
                column=i % 2,
                sticky="nsew",
                padx=10,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 19, "bold")
            ).pack(pady=(25, 10))

            ctk.CTkLabel(
                card,
                text=desc,
                font=("Arial", 13),
                text_color="gray"
            ).pack(pady=5)
    # ==============================
    # PDF Reader Page
    # ==============================

    def show_pdf_page(self):

        if self.language == "en":
            title = "Upload your lecture PDF"
            button_text = "Choose PDF File"
            empty_text = "No PDF selected"
        else:
            title = "ارفع ملف المحاضرة PDF"
            button_text = "اختيار ملف PDF"
            empty_text = "لم يتم اختيار ملف"

        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Arial", 24, "bold")
        ).pack(pady=(60, 25))

        self.pdf_label = ctk.CTkLabel(
            self.content,
            text=empty_text,
            font=("Arial", 14),
            text_color="gray"
        )

        self.pdf_label.pack(pady=15)

        ctk.CTkButton(
            self.content,
            text=button_text,
            width=200,
            height=45,
            command=self.select_pdf
        ).pack(pady=20)

    def select_pdf(self):

     path = filedialog.askopenfilename(
        title="Select PDF",
        filetypes=[("PDF Files", "*.pdf")]
    )

     if not path:
        return

     try:
        import mani

        self.pdf_path = path

        self.pdf_label.configure(
            text="Reading PDF..."
        )

        self.root.update_idletasks()

        text = mani.read_pdf_file(path)

        if text and text.strip():

            self.current_pdf_text = text

            self.pdf_label.configure(
                text="PDF loaded successfully!",
                text_color="green"
            )

            print("PDF TEXT LOADED:", len(text))

        else:

            self.current_pdf_text = ""

            self.pdf_label.configure(
                text="No text found in PDF",
                text_color="red"
            )

     except Exception as error:

        self.pdf_label.configure(
            text="PDF Error"
        )

        print("ERROR:", error)

    # ==============================
    # Other Pages
    # ==============================

    def show_placeholder(self):

        if self.language == "en":
            message = "This section will be connected to the AI functions."
            note = "Feature integration is the next development step."
        else:
            message = "سيتم ربط هذا القسم بدوال الذكاء الاصطناعي."
            note = "ربط الميزات هو الخطوة القادمة من التطوير."

        ctk.CTkLabel(
            self.content,
            text=message,
            font=("Arial", 20, "bold"),
            wraplength=650
        ).pack(pady=(100, 15))

        ctk.CTkLabel(
            self.content,
            text=note,
            font=("Arial", 14),
            text_color="gray"
        ).pack(pady=10)

    # ==============================
    # Theme Switch
    # ==============================

    def toggle_theme(self):

        if self.theme == "dark":

            self.theme = "light"
            ctk.set_appearance_mode("light")

            self.theme_button.configure(
                text="Dark Mode"
            )

        else:

            self.theme = "dark"
            ctk.set_appearance_mode("dark")

            self.theme_button.configure(
                text="Light Mode"
            )

    # ==============================
    # Language Switch
    # ==============================

    def toggle_language(self):

        if self.language == "en":

            self.language = "ar"
            self.language_button.configure(
                text="English"
            )

        else:

            self.language = "en"
            self.language_button.configure(
                text="العربية"
            )

        self.update_page()


# ==============================
# Run Application
# ==============================

if __name__ == "__main__":

    root = ctk.CTk()

    app = AIStudyAssistant(root)

    root.mainloop()