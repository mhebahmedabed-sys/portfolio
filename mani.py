from pypdf import PdfReader# قرائة المفات
import fitz #  ocr قرائة الملفات الممسوحة ب 
import pytesseract # ocr تحو الصور الى نص 
from PIL import Image , ImageEnhance,ImageFilter # مكاتب تحسين الصورة وتوضيحها لتحسين القرائة
from pathlib import Path # مسارات الملفات
from transformers import AutoTokenizer,AutoModelForSeq2SeqLM,AutoModelForQuestionAnswering,pipeline #مكتبة تحميل نماذج الكاء الاصطناعي الجاهزة
tokenizer = AutoTokenizer.from_pretrained("facebook/bart-large-cnn",local_files_only= True) #يحول النص الى ارقام والعكس ليفهمهما الذكاء الاصطناعي (نموذج التلخيص بارت, تحميل الملفات داخل الجهاز دون انترنت)
model = AutoModelForSeq2SeqLM.from_pretrained("facebook/bart-large-cnn",local_files_only= True)#AutoModelForSeq2SeqLM: نموذج يأخذ نصاً ويُخرج نصاً آخر، ويُستخدم للتلخيص والترجمة.
qa_tokenizer = AutoTokenizer.from_pretrained("deepset/roberta-base-squad2",local_files_only= True)#AutoModelForQuestionAnswering: نموذج يستخرج إجابة سؤال من نص تعطيه إياه.
qa_model = AutoModelForQuestionAnswering.from_pretrained("deepset/roberta-base-squad2",local_files_only= True)#qa_model = نموذج الأسئلة والأجوبة. هو إنجليزي أيضاً، والجزء squad2 يعني أنه قادر على الرد بأن الجواب غير موجود في النص.
translator = pipeline ("translation", model="Helsinki-NLP/opus-mt-en-ar")#سم النموذج، وهو إنجليزي  عربي. يُحمَّل ويُحفظ على جهازك، وهو يحتاج إنترنت في أول تشغيل فقط، وبعدها يعمل من الذاكرة المحفوظة.

def translate_to_arabic(text):
    result = translator(text, max_length=512)
    return result[0]["translation_text"] #الأداة ترجع قائمة فيها قاموس تأخذ العنصر الأول و تأخذ الترجمة من القاموس بمفتاحها.

def translate_to_arabic(text):#تعريف دالة تستقبل نصاً 
#()"pt" تعني بصيغة PyTorch.إنجليزياً يحوّل النص إلى أرقام. 
    inputs = pipeline(
        text,
        return_tensors="pt",
        truncation=True,#تقطع النص إذا زاد عن 512 وحدة، فالنص الطويل سيُقطع ولن يُترجم الباقي
        max_length=512
    )

    outputs = pipeline.generate(
        **inputs,
        max_new_tokens=256
    )#النموذج يولّد الترجمة. العلامتان ** تفكّان القاموس إلى معاملات منفصلة

    translation = pipeline.decode(
        outputs[0],#يأخذ أول نتيجة ويحوّلها من أرقام إلى نص عربي، ل 
        skip_special_tokens=True # pad ويحذف الرموز الخاصة مثل 
    )

    return translation # تُرجع الدالة الترجمة
pdf_folder = Path("pdfs") # بجانب مكانpdfs يحدد مجلداً اسمه  البرنامج، لا يتحقق هنا من وجوده
def clean_text(text): # دالة تنظّف النص المستخرج.

    lines = text.splitlines()#يقسم النص إلى قائمة أسطر

    cleaned_lines=[]# قائمة فارغة لتجميع الأسطر النظيفة

    for line in lines:#يمر على الاسطر

        line = line.strip()#يحذف المسافات من بداية السطر ونهايته

        if line : #اذا كان السطر غير فارغ
            cleaned_lines.append(line) #يضيفه للقائمة
        

    cleaned_text = "\n".join(cleaned_lines)#يجمع الأسطر في نص واحد، بينها سطر جديد.

    return cleaned_text # يُرجع النص النظيف
def split_text(text, chunk_size=800):
    words = text.split()#يقسم النص الى قائمة كلمات حسب المسافات
    chunks = []
    for i in range(0, len(words), chunk_size):#تصنع ارقام باخر ثلاث قيم الاولى 0 وهي البداية والثانية len(words) وهي عدد الكلمات كله وهي النهاية والثالثة chunk_size وهي حجم القفزة يعني اذا عندك 2000 كلمة تكون قيم i هي 0 ثم 800 ثم 1600
        chunk = " ".join(words[i:i + chunk_size])#يرجع الكلمات نصا واحدا ويضع بينها مسافة
        chunks.append(chunk)
    return chunks
#نقطع النص الى قطع لنه لا يتحمل اكثر من 800

def ocr_pdf():
    pdf_name = input("Enter PDF file name:")
    file_path = pdf_folder /pdf_name #علامة/  تدمج المسار يعني تصير النتيجة pdfs ثم اسم الملف
    if not file_path.exists(): #يتحقق هل الملف موجود فعلا
        print("PDF file not found!")
        return ""

    doc = fitz.open(file_path)#  fitz يفتح ملف بمكتبة 
    full_text = ""#  نص فاضي نجمع فيه كل ما نقرأه
    print("\n Starting OCR...")
    for page_number, page in enumerate(doc,1):#  يمر على صفحات الملف صفحة صفحة و 
        # enumerate تعطيك رقم الصفحة مع الصفحة نفسها والرقم 1 داخل القوس يعني ان العد يبدأ من 1 بدل 0
        print(f"Reading page {page_number}/ {len(doc)}...") 
        pix = page.get_pixmap(matrix=fitz.Matrix(2,2))# يحول الصفحة الى صورة من نقاط والـ Matrix(2,2) داخل القوس تكبر الصورة مرتين بالعرض ومرتين بالطول فتصير اوضح وقراءتها اسهل
        image = Image.frombytes("RGB",[pix.width,pix.height], pix.samples)# يبني صورة من البيانات الخام
        image = image.convert("L")# يحول الصورة الى رمادي وحرف ل  يعني درجات الرمادي وهذا يساعد الـ ocr 
        image = ImageEnhance.Contrast(image).enhance(2)# ينشئ اداة تحكم في التباين ثم enhance(2) تضاعف التباين والقيمة 1 تعني بدون تغيير
        image = image.filter(ImageFilter.SHARPEN)# يطبق فلتر يزيد حدة حواف الحروف
        text = pytesseract.image_to_string(image)# يقرا الصورة ويستخرج منها النص
        full_text += text + "\n"#يضيف نص الصفحة الى النص الكامل مع سطر جديد
    doc.close()# يغلق الملف
    print("\n OCR completed!")
    print("\n--- OCR TEXT---")
    print(full_text[:3000])# يطبع اول 3000 كلمة
    return full_text

def read_pdf():#
    pdf_name = input("Enter PDF file name:")
    file_path= pdf_folder/ pdf_name
    if not file_path.exists():
        print("PDF file not found!")
        return 

    # import PyPDF2
    full_text = ""
    with open (file_path , "rb") as file:
        reader = PdfReader(file)
        #reader = PyPDF2.PdfReader(file)

    
    
         #print("n PDF Content:\n")
        for page_number , page in enumerate(reader.pages ,1):
            text = page.extract_text()

            if text:
                full_text += text +"\n"
            
        print("\n PDF read successfuiiy!")
        print("\nNumber of pages:", len(reader.pages))
        print("\n---PDF TEXT---")
        print(full_text[:3000])
        return full_text
def read_pdf_file(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("PDF file not found!")

    doc = fitz.open(file_path)
    full_text = ""

    for page_number, page in enumerate(doc, 1):
        print(f"Reading page {page_number}/{len(doc)}")

        text = page.get_text("text")

        if not text.strip():
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            image = image.convert("L")
            image = ImageEnhance.Contrast(image).enhance(2)
            image = image.filter(ImageFilter.SHARPEN)

            text = pytesseract.image_to_string(image)

        full_text += text + "\n"

    doc.close()
    return full_text
def summarize_text(text):
    chunks = split_text(text)
    summaries = []
    for i, chunk in enumerate(chunks,1):
        print(f"\nSummarizing part {i}/{len(chunks)}...")

        inputs = tokenizer(

            chunk,
            max_length =1024,
            truncation = True,
            return_tensors = "pt"

        )

        summary_ids = model.generate(
            inputs["input_ids"],
            max_length=150,
            min_length=30,
            num_beams=4,
            early_stopping=True

        )

        summary = tokenizer.decode(
            summary_ids[0],
            skip_special_tokens = True

        )

        summaries.append(summary)
    return "\n\n".join(summaries)

def save_summary(summary):
    summaries_folder = Path("summaries")
    summaries_folder.mkdir(exist_ok = True)

    file_name = input ("Enter summary file name :")

    file_path = summaries_folder / file_name

    with open(file_path,"w",encoding = "utf-8") as file :
        file.write(summary)

    print(f"\nSummary saved successfully:{file_path}")

def view_summaries():
    summaries_folder = Path("summaries")


    if not summaries_folder.exists():
        print("No summaries found!")
        return

    files = list(summaries_folder.glob("*.txt"))

    if not files:
            print("No summaries found!")
            return

    print("\n==== SAVED SUMMARIES====")

    for i, file in enumerate(files,1):
                print(f"{i}. {file.name}")

    choice = input("\n Enter choice number: ")

    if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(files):
                with open (files[choice-1],"r", encoding="utf-8") as f:
                    summary = f.read()

                print("\n====SUMMARY====")
                print(summary)
            else:
                print("Invalid choice!")
    else:
            print("Plase enter a number!")
        
lectures = []

current_pdf_text = ""

file_path = Path(__file__).parent/"lectures.txt"

def save_lectures():
    with open(file_path,"w",encoding="utf-8") as file:
        for lecture in lectures:
            file.write(lecture + "\n")



def load_lectures():
    try:
        with open (file_path , "r", encoding="utf-8") as file:
            for line in file :
                lectures.append(line.strip())

    except FileNotFoundError:
        pass

def show_menu():

 print("\n===============")
 print("AI STUDY ASSISTNT")
 print("=================")
 print("1.Add Lecture")
 print("2.View Lecture")
 print("3.Search")
 print("4.Exit")
 print("5.Read PDF")
 print("6.Summarize PDF")
 print("7.View Saved Summaries")
 print("8.Ask Question")
 print("9.Generate Quiz")

def add_lecture():
   
    lecture = input("Enter lecture:")
    if lecture.strip()== "":
        print ("Lecture cannot be empty.")
    else:     
     lectures.append(lecture)
     save_lectures()
     print("Lecture added successfully!")
def view_lecture():
  
    if len(lectures)==0:

        print("\n No lecture found.")
    else: 
        print("\n Your Lecture:")
        for i, lecture in enumerate(lectures,1):
            print(f"{i}. {lecture}")
def search_lecture():

    if len(lectures)==0:

        print("\nNo lecture available.")

    else:

     search = input("Enter search word:")
     found= False

     for lecture in lectures:
         if search.lower() in lecture.lower():
            print("Found:", lecture)
            found = True

     if not found:
        print("No metching lecture found.")       

load_lectures()

import torch
def ask_question(text, question):

    if not text.strip():
        return "Please load a PDF first."

    if not question.strip():
        return "Please enter a question."

    words = question.lower().split()
    sentences = text.split(".")

    results = []

    for sentence in sentences:
        sentence_lower = sentence.lower()

        if any(word in sentence_lower for word in words):
            results.append(sentence.strip())

    if not results:
        return "No relevant information found."

    context = " ".join(results[:5])

    inputs = qa_tokenizer(
        question,
        context,
        max_length=512,
        truncation=True,
        return_tensors="pt"
    )

    outputs = qa_model(**inputs)

    start_position = outputs.start_logits.argmax()
    end_position = outputs.end_logits.argmax()

    if end_position < start_position:
        return "No clear answer found."

    answer_tokens = inputs["input_ids"][
        0, start_position:end_position + 1
    ]

    answer = qa_tokenizer.decode(
        answer_tokens,
        skip_special_tokens=True
    )

    return answer
def generate_quiz(text):

    import re
    import random

    sentences = re.split(r'[.!?\n]+', text)

    useful_sentences = []

    for sentence in sentences:
        sentence = sentence.strip()

        if len(sentence.split()) >= 8:
            if sentence not in useful_sentences:
                useful_sentences.append(sentence)

    if len(useful_sentences) < 4:
        return []

    random.shuffle(useful_sentences)

    selected = useful_sentences[:10]

    quiz_questions = []

    for i, sentence in enumerate(selected, 1):

        words = sentence.split()

        if i % 2 == 1:

            wrong_options = random.sample(
                [s for s in useful_sentences if s != sentence],
                3
            )

            options = wrong_options + [sentence]

            random.shuffle(options)

            correct_answer = options.index(sentence)

            question = {
                "type": "MCQ",
                "question": "Which statement is found in the lecture?",
                "options": options,
                "answer": correct_answer
            }

        else:

            word_index = random.randrange(len(words))

            correct_word = re.sub(
                r'^[^\w]+|[^\w]+$',
                '',
                words[word_index]
            )

            if not correct_word:
                continue

            question_words = words.copy()

            question_words[word_index] = "__"

            question = {
                "type": "Fill",
                "question": "Complete the sentence: " + " ".join(question_words),
                "answer": correct_word
            }

        quiz_questions.append(question)

    return quiz_questions
if __name__ == "__main__":

    while True:

        show_menu()
        choice = input("\nChoose an option: ")

        if choice == "1":
            add_lecture()

        elif choice == "2":
            view_lecture()

        elif choice == "3":
            search_lecture()

        elif choice == "4":
            print("\nThank you for using AI Study Assistant")
            print("Goodbye!")
            break

        elif choice == "5":
            read_pdf()

        elif choice == "6":

            full_text = ocr_pdf()
            current_pdf_text = full_text

            if full_text:
                cleaned_text = clean_text(full_text)
                summary = summarize_text(cleaned_text)

                print("\n==== PDF SUMMARY ====")
                print(summary)

                save_summary(summary)

            else:
                print("No text found.")

        elif choice == "7":
            view_summaries()

        elif choice == "8":

            if current_pdf_text:
                ask_question(clean_text(current_pdf_text))
            else:
                print("No PDF loaded. Please choose option 6 first.")

        elif choice == "9":

            if current_pdf_text:
                generate_quiz(clean_text(current_pdf_text))
            else:
                print("No PDF loaded. Please choose option 6 first.")

        else:
            print("Invalid choice!")