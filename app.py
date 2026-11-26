import html
import json
import os
import random

import gradio as gr

# =====================================================
# ENGLISHQUEST
# Aplikasi belajar bahasa Inggris berbasis Gradio
# =====================================================


def esc(text):
    return html.escape(str(text))


def mcq(q, choices, answer, explanation, keep_order=False):
    """Membuat satu soal pilihan ganda (dan memastikan kunci jawabannya valid)."""
    assert answer in choices, f"Jawaban tidak ada di pilihan: {q}"
    return {
        "q": q,
        "choices": list(choices),
        "answer": answer,
        "explanation": explanation,
        "keep_order": keep_order,
    }


# =====================================================
# DATA: VOCABULARY CORNER (14 kata per kategori)
# =====================================================

category_icons = {
    "Animals": "🐾",
    "Food & Drinks": "🍎",
    "Education": "🎓",
    "Technology": "💻",
    "Daily Activities": "⏰",
}

vocabulary_data = {
    "Animals": [
        ("Cat", "Kucing", "The cat is sleeping."),
        ("Elephant", "Gajah", "The elephant is very big."),
        ("Butterfly", "Kupu-kupu", "A butterfly can fly."),
        ("Rabbit", "Kelinci", "The rabbit eats carrots."),
        ("Dog", "Anjing", "The dog barks at strangers."),
        ("Bird", "Burung", "The bird sings in the tree."),
        ("Fish", "Ikan", "The fish swims in the pond."),
        ("Horse", "Kuda", "The horse runs very fast."),
        ("Cow", "Sapi", "The cow gives us milk."),
        ("Tiger", "Harimau", "The tiger lives in the forest."),
        ("Monkey", "Monyet", "The monkey likes bananas."),
        ("Chicken", "Ayam", "The chicken lays an egg."),
        ("Duck", "Bebek", "The duck swims on the lake."),
        ("Snake", "Ular", "The snake moves slowly."),
    ],
    "Food & Drinks": [
        ("Bread", "Roti", "I eat bread for breakfast."),
        ("Milk", "Susu", "She drinks milk every morning."),
        ("Vegetables", "Sayuran", "Vegetables are healthy."),
        ("Juice", "Jus", "He likes orange juice."),
        ("Rice", "Nasi", "We eat rice every day."),
        ("Egg", "Telur", "My father fries an egg."),
        ("Fruit", "Buah", "I eat fruit after lunch."),
        ("Water", "Air", "Drink enough water every day."),
        ("Tea", "Teh", "My grandmother drinks tea in the afternoon."),
        ("Coffee", "Kopi", "My uncle drinks coffee at night."),
        ("Noodles", "Mi", "I cook noodles for dinner."),
        ("Cheese", "Keju", "She puts cheese on her sandwich."),
        ("Sugar", "Gula", "Do not add too much sugar."),
        ("Salt", "Garam", "The soup needs a little salt."),
    ],
    "Education": [
        ("Teacher", "Guru", "My teacher is kind."),
        ("Library", "Perpustakaan", "I read books in the library."),
        ("Homework", "Pekerjaan rumah", "I do my homework."),
        ("Notebook", "Buku catatan", "This is my notebook."),
        ("Student", "Siswa", "Every student must wear a uniform."),
        ("Classroom", "Ruang kelas", "Our classroom is clean."),
        ("Lesson", "Pelajaran", "Today's lesson is about animals."),
        ("Exam", "Ujian", "I study hard for the exam."),
        ("Pencil", "Pensil", "I write with a pencil."),
        ("Dictionary", "Kamus", "I use a dictionary to find new words."),
        ("Subject", "Mata pelajaran", "English is my favorite subject."),
        ("Schedule", "Jadwal", "Please check the class schedule."),
        ("Uniform", "Seragam", "We wear a uniform on Monday."),
        ("Principal", "Kepala sekolah", "The principal gives a speech."),
    ],
    "Technology": [
        ("Computer", "Komputer", "I use a computer to study."),
        ("Keyboard", "Papan ketik", "The keyboard is black."),
        ("Internet", "Internet", "The internet helps us learn."),
        ("Website", "Situs web", "I visit an English website."),
        ("Mouse", "Tetikus", "Move the mouse and click the icon."),
        ("Screen", "Layar", "The screen is too bright."),
        ("Laptop", "Laptop", "My brother carries his laptop to school."),
        ("Password", "Kata sandi", "Never share your password."),
        ("Software", "Perangkat lunak", "This software is free."),
        ("Download", "Unduh", "I download a video lesson."),
        ("Battery", "Baterai", "My phone battery is low."),
        ("Camera", "Kamera", "The camera takes clear photos."),
        ("Application", "Aplikasi", "This application helps me learn English."),
        ("Charger", "Pengisi daya", "I forgot my charger at home."),
    ],
    "Daily Activities": [
        ("Wake up", "Bangun tidur", "I wake up at six."),
        ("Study", "Belajar", "I study English every day."),
        ("Cook", "Memasak", "My mother can cook."),
        ("Exercise", "Berolahraga", "I exercise every morning."),
        ("Take a bath", "Mandi", "I take a bath before breakfast."),
        ("Brush teeth", "Menyikat gigi", "I brush my teeth twice a day."),
        ("Have breakfast", "Sarapan", "We have breakfast at seven."),
        ("Go to school", "Pergi ke sekolah", "I go to school by bus."),
        ("Clean the room", "Membersihkan kamar", "I clean the room on Sunday."),
        ("Wash dishes", "Mencuci piring", "My sister washes the dishes."),
        ("Go to bed", "Pergi tidur", "I go to bed at nine."),
        ("Read a book", "Membaca buku", "I read a book before sleeping."),
        ("Help parents", "Membantu orang tua", "I help my parents at home."),
        ("Watch TV", "Menonton televisi", "We watch TV together at night."),
    ],
}

# =====================================================
# DATA: GRAMMAR ZONE (penjelasan lengkap)
# =====================================================

grammar_icons = {
    "Simple Present Tense": "⏰",
    "Simple Past Tense": "⏪",
    "Present Continuous Tense": "▶️",
    "Simple Future Tense": "⏩",
    "Parts of Speech": "🧩",
    "Subject-Verb Agreement": "🤝",
    "Articles (A, An, The)": "🔤",
}

grammar_data = {
    "Simple Present Tense": """
## ⏰ Simple Present Tense

### 📌 Kapan digunakan?
1. **Kebiasaan / rutinitas** – *I brush my teeth every morning.*
2. **Fakta umum** – *The sun rises in the east.*
3. **Jadwal tetap** – *The bus leaves at seven o'clock.*
4. **Perasaan dan keadaan** – *She likes music. He knows the answer.*

### 🧩 Pola kalimat

| Jenis | Rumus | Contoh |
|---|---|---|
| Positif (+) | Subject + Verb 1 (s/es) | She studies English every day. |
| Negatif (-) | Subject + do/does + not + Verb 1 | He does not like coffee. |
| Tanya (?) | Do/Does + Subject + Verb 1? | Do they play football? |

> **Ingat:** *does* dipakai untuk **he, she, it**. *do* dipakai untuk **I, you, we, they**.
> Setelah do/does, kata kerja kembali ke bentuk dasar (tanpa -s).

### ✍️ Aturan penambahan -s / -es (untuk he, she, it)
- Umumnya tambah **-s**: work → works, read → reads
- Berakhiran **-s, -sh, -ch, -x, -o** tambah **-es**: watch → watches, go → goes, wash → washes
- Konsonan + **y** → **-ies**: study → studies, cry → cries
- Vokal + **y** tambah **-s**: play → plays, enjoy → enjoys
- Kata khusus: **have → has**

### ⏱️ Kata keterangan yang sering muncul
always (selalu), usually (biasanya), often (sering), sometimes (kadang-kadang), never (tidak pernah), every day (setiap hari), on Sundays (pada hari Minggu).

### ⚠️ Kesalahan umum
- ❌ She **go** to school. → ✅ She **goes** to school.
- ❌ He **doesn't likes** tea. → ✅ He **doesn't like** tea.
- ❌ **Does** they play? → ✅ **Do** they play?

### 📝 Contoh lainnya
- My father works in a bank.
- We do not watch TV in the morning.
- Does your sister speak English?
""",
    "Simple Past Tense": """
## ⏪ Simple Past Tense

### 📌 Kapan digunakan?
Untuk kegiatan atau kejadian yang **sudah selesai pada masa lampau** dan waktunya jelas.
- *I visited my grandmother yesterday.*
- *She watched a movie last night.*

### 🧩 Pola kalimat

| Jenis | Rumus | Contoh |
|---|---|---|
| Positif (+) | Subject + Verb 2 | They played badminton yesterday. |
| Negatif (-) | Subject + did not + Verb 1 | She did not eat breakfast. |
| Tanya (?) | Did + Subject + Verb 1? | Did you finish your homework? |

> **Ingat:** setelah **did / did not**, kata kerja kembali ke **Verb 1** (bentuk dasar).
> ❌ *She did not **went**.* → ✅ *She did not **go**.*

### ✍️ Regular verbs (beraturan): tambah -ed
- Umumnya + **ed**: play → played, visit → visited
- Berakhiran **e** + **d**: live → lived, dance → danced
- Konsonan + **y** → **ied**: study → studied, cry → cried
- Satu vokal + satu konsonan, digandakan: stop → stopped, plan → planned

### 🔁 Irregular verbs (tidak beraturan) yang sering dipakai

| Verb 1 | Verb 2 | Arti |
|---|---|---|
| go | went | pergi |
| eat | ate | makan |
| see | saw | melihat |
| buy | bought | membeli |
| have | had | memiliki |
| make | made | membuat |
| write | wrote | menulis |
| take | took | mengambil |
| come | came | datang |
| read | read (dibaca "red") | membaca |

### 👤 Kata kerja "to be" di masa lampau
- I / he / she / it → **was** (She was happy.)
- you / we / they → **were** (They were at home.)
- Negatif: was not (wasn't), were not (weren't).

### ⏱️ Penanda waktu
yesterday, last night, last week, last year, two days ago, in 2020, when I was a child.

### ⚠️ Kesalahan umum
- ❌ I **go** to the market yesterday. → ✅ I **went** to the market yesterday.
- ❌ Did she **visited** you? → ✅ Did she **visit** you?
""",
    "Present Continuous Tense": """
## ▶️ Present Continuous Tense

### 📌 Kapan digunakan?
1. Kegiatan yang **sedang berlangsung sekarang** – *I am studying English now.*
2. Kegiatan yang berlangsung **di sekitar waktu ini** – *She is learning to swim this month.*
3. **Rencana dekat** yang sudah pasti – *We are visiting Bali tomorrow.*

### 🧩 Pola kalimat

| Jenis | Rumus | Contoh |
|---|---|---|
| Positif (+) | Subject + am/is/are + Verb-ing | She is reading a book. |
| Negatif (-) | Subject + am/is/are + not + Verb-ing | They are not playing football. |
| Tanya (?) | Am/Is/Are + Subject + Verb-ing? | Are you studying? |

### 👤 Pilihan am / is / are
- **I** → **am** (I am eating.)
- **He, She, It** → **is** (She is cooking.)
- **You, We, They** → **are** (They are running.)

### ✍️ Aturan penulisan -ing
- Umumnya + **ing**: read → reading, play → playing
- Berakhiran **e**, hilangkan e: write → writing, make → making
- Satu vokal + satu konsonan, digandakan: run → running, swim → swimming, sit → sitting
- Berakhiran **ie** → **ying**: lie → lying

### ⏱️ Penanda waktu
now, right now, at the moment, today, this week, look!, listen!

### 🚫 Kata kerja yang jarang dipakai dengan -ing
like, love, know, want, need, understand, believe.
- ❌ I am knowing the answer. → ✅ I **know** the answer.

### ⚠️ Kesalahan umum
- ❌ She **reading** a book. → ✅ She **is reading** a book.
- ❌ They **is** playing. → ✅ They **are** playing.
""",
    "Simple Future Tense": """
## ⏩ Simple Future Tense

### 📌 Kapan digunakan?
Untuk kejadian yang **akan terjadi** pada masa depan.

### 🧩 Dua bentuk yang sering dipakai

| Bentuk | Rumus | Dipakai untuk | Contoh |
|---|---|---|---|
| **will** | Subject + will + Verb 1 | keputusan spontan, prediksi, janji | I will help you. |
| **be going to** | Subject + am/is/are + going to + Verb 1 | rencana yang sudah dibuat | We are going to visit Bali. |

### 🧩 Pola dengan will
- (+) She **will visit** her grandmother tomorrow.
- (-) She **will not (won't) visit** her grandmother.
- (?) **Will** she **visit** her grandmother?

### ⏱️ Penanda waktu
tomorrow, next week, next month, next year, soon, in two days, tonight.

### ⚠️ Kesalahan umum
- ❌ She will **visits** me. → ✅ She will **visit** me. (setelah will selalu Verb 1)
- ❌ I will to go. → ✅ I will go.
""",
    "Parts of Speech": """
## 🧩 Parts of Speech (Jenis Kata)

Parts of speech adalah pengelompokan kata berdasarkan **fungsinya dalam kalimat**.

| Jenis kata | Fungsi | Contoh | Dalam kalimat |
|---|---|---|---|
| **Noun** (kata benda) | menamai orang, benda, tempat, ide | book, teacher, Jakarta | The **teacher** has a **book**. |
| **Pronoun** (kata ganti) | menggantikan noun | I, you, he, she, it, we, they | **She** is my sister. |
| **Verb** (kata kerja) | menyatakan tindakan atau keadaan | read, write, is | I **read** every day. |
| **Adjective** (kata sifat) | menjelaskan noun | beautiful, smart, tall | She is a **smart** student. |
| **Adverb** (kata keterangan) | menjelaskan verb, adjective, atau adverb lain | quickly, slowly, very | He runs **quickly**. |
| **Preposition** (kata depan) | menunjukkan hubungan tempat/waktu | in, on, under, at | The cat is **under** the table. |
| **Conjunction** (kata hubung) | menghubungkan kata/kalimat | and, but, or, because | I was tired **but** happy. |
| **Interjection** (kata seru) | mengungkapkan emosi | wow, oh, oops | **Wow**, this is amazing! |

### 🔍 Cara menebak jenis kata
- Bisa didahului **the / a / my**? Kemungkinan besar **noun**.
- Menjelaskan **bagaimana** sesuatu dilakukan dan sering berakhiran **-ly**? **Adverb**.
- Berada di depan noun dan menjelaskan sifatnya? **Adjective**.

### ⚠️ Satu kata bisa punya banyak fungsi
- *I **study** English.* (verb)
- *My **study** is long.* (noun)
""",
    "Subject-Verb Agreement": """
## 🤝 Subject-Verb Agreement (Kesesuaian Subjek dan Kata Kerja)

Kata kerja harus **sesuai** dengan subjeknya, singular (tunggal) atau plural (jamak).

### 📌 Aturan dasar (Simple Present)
- **He, She, It** + Verb **-s/-es** → *She likes reading.*
- **I, You, We, They** + Verb 1 → *They like reading.*

### 📌 Aturan penting lainnya

| Aturan | Contoh |
|---|---|
| Subjek tunggal berupa nama/benda → verb + s | My mother cooks. / Budi goes to school. |
| Subjek jamak → verb dasar | My parents work. / The students study. |
| **Everyone, everybody, someone, nobody** dianggap tunggal | Everyone **is** happy. |
| Dua subjek dengan **and** → jamak | Tom **and** Ani **play** chess. |
| **There is** + tunggal / **There are** + jamak | There **is** a book. / There **are** two books. |
| Kata **news, mathematics** tampak jamak tetapi tunggal | The news **is** good. |

### 🧩 Kata kerja "to be"

| Subject | Present | Past |
|---|---|---|
| I | am | was |
| He / She / It | is | was |
| You / We / They | are | were |

### ⚠️ Kesalahan umum
- ❌ She **go** to school. → ✅ She **goes** to school.
- ❌ The children **is** happy. → ✅ The children **are** happy.
- ❌ Everyone **are** here. → ✅ Everyone **is** here.
""",
    "Articles (A, An, The)": """
## 🔤 Articles (A, An, The)

Article adalah kata kecil yang berada di depan noun.

### 📌 A dan An (belum spesifik, hanya untuk noun tunggal)
- **a** dipakai sebelum **bunyi konsonan**: *a book, a teacher, a university* (dibaca "yu").
- **an** dipakai sebelum **bunyi vokal** (a, i, u, e, o): *an apple, an egg, an hour* (h tidak dibaca).

### 📌 The (sudah spesifik / sudah diketahui)
- Benda yang sudah disebut: *I have a cat. **The** cat is white.*
- Hanya ada satu: *the sun, the moon, the Internet.*
- Diketahui oleh pembicara dan pendengar: *Please open **the** door.*

### 🚫 Tidak memakai article
- Noun jamak umum: *I like **cats**.*
- Bahasa dan nama negara umumnya: *She speaks English.*
- Nama makanan/olahraga umum: *We play football.*

### ⚠️ Kesalahan umum
- ❌ I have **a** orange. → ✅ I have **an** orange.
- ❌ She is **a** honest girl. → ✅ She is **an** honest girl.
""",
}

# =====================================================
# DATA: VOCABULARY QUIZ (20 soal)
# =====================================================

vocabulary_quiz = [
    mcq("What is the meaning of 'Library'?", ["Rumah sakit", "Perpustakaan", "Sekolah", "Pasar"], "Perpustakaan", "Library means perpustakaan."),
    mcq("What is the English word for 'Kupu-kupu'?", ["Butterfly", "Rabbit", "Elephant", "Tiger"], "Butterfly", "Kupu-kupu means butterfly."),
    mcq("What does 'Vegetables' mean?", ["Buah-buahan", "Minuman", "Sayuran", "Makanan"], "Sayuran", "Vegetables means sayuran."),
    mcq("What is the meaning of 'Exercise'?", ["Tidur", "Berolahraga", "Memasak", "Membaca"], "Berolahraga", "Exercise means berolahraga."),
    mcq("What does 'Notebook' mean?", ["Buku catatan", "Papan tulis", "Meja", "Pensil"], "Buku catatan", "Notebook means buku catatan."),
    mcq("What does 'Elephant' mean?", ["Kuda", "Gajah", "Harimau", "Sapi"], "Gajah", "Elephant means gajah."),
    mcq("What is the English word for 'Kucing'?", ["Dog", "Duck", "Cat", "Rabbit"], "Cat", "Kucing means cat."),
    mcq("What does 'Teacher' mean?", ["Siswa", "Guru", "Kepala sekolah", "Penjaga"], "Guru", "Teacher means guru."),
    mcq("What is the English phrase for 'Sarapan'?", ["Have breakfast", "Take a bath", "Go to bed", "Wash dishes"], "Have breakfast", "Sarapan means have breakfast."),
    mcq("What does 'Password' mean?", ["Layar", "Baterai", "Kata sandi", "Kamera"], "Kata sandi", "Password means kata sandi."),
    mcq("What is the English word for 'Telur'?", ["Egg", "Rice", "Cheese", "Salt"], "Egg", "Telur means egg."),
    mcq("What does 'Exam' mean?", ["Jadwal", "Seragam", "Ujian", "Pelajaran"], "Ujian", "Exam means ujian."),
    mcq("What does 'Battery' mean?", ["Baterai", "Aplikasi", "Perangkat lunak", "Tetikus"], "Baterai", "Battery means baterai."),
    mcq("What is the English word for 'Kamus'?", ["Notebook", "Dictionary", "Library", "Schedule"], "Dictionary", "Kamus means dictionary."),
    mcq("What does 'Chicken' mean?", ["Bebek", "Burung", "Ayam", "Ikan"], "Ayam", "Chicken means ayam."),
    mcq("What is the English word for 'Garam'?", ["Sugar", "Salt", "Tea", "Milk"], "Salt", "Garam means salt."),
    mcq("What does 'Screen' mean?", ["Layar", "Papan ketik", "Kamera", "Internet"], "Layar", "Screen means layar."),
    mcq("What does 'Study' mean?", ["Memasak", "Bangun tidur", "Belajar", "Mandi"], "Belajar", "Study means belajar."),
    mcq("What does 'Classroom' mean?", ["Ruang kelas", "Perpustakaan", "Kantin", "Lapangan"], "Ruang kelas", "Classroom means ruang kelas."),
    mcq("What is the English word for 'Ular'?", ["Snake", "Monkey", "Horse", "Cow"], "Snake", "Ular means snake."),
]

# =====================================================
# DATA: GRAMMAR QUIZ (10 soal)
# =====================================================

grammar_quiz = [
    mcq("She _____ to school every day.", ["go", "goes", "going", "gone"], "goes", "She is third-person singular, so the verb takes -es in Simple Present."),
    mcq("They _____ football yesterday.", ["play", "plays", "played", "playing"], "played", "Yesterday indicates Simple Past Tense."),
    mcq("I _____ studying English now.", ["am", "is", "are", "be"], "am", "I is followed by am in Present Continuous."),
    mcq("Which word is an adjective?", ["Beautiful", "Run", "Table", "Quickly"], "Beautiful", "Beautiful describes a noun, so it is an adjective."),
    mcq("He _____ coffee every morning.", ["drink", "drinks", "drinking", "drank"], "drinks", "He takes the verb with -s in Simple Present."),
    mcq("_____ she study English every day?", ["Do", "Does", "Is", "Are"], "Does", "Use does with he/she/it in Simple Present questions."),
    mcq("We _____ not at home yesterday.", ["was", "were", "are", "is"], "were", "We uses were in the past tense of 'to be'."),
    mcq("She is _____ a letter now.", ["write", "writes", "writing", "wrote"], "writing", "Present Continuous uses am/is/are + verb-ing."),
    mcq("I have _____ orange in my bag.", ["a", "an", "the", "two"], "an", "Orange begins with a vowel sound, so we use an."),
    mcq("Tomorrow, they _____ help us clean the school.", ["will", "are", "did", "is"], "will", "Will + Verb 1 expresses the future."),
]

# =====================================================
# DATA: READING ROOM (sesuai tingkat)
# =====================================================

reading_data = {
    "The School Garden": {
        "level": "Beginner",
        "paragraphs": [
            "Last Monday, the students of Green School started a gardening project. They planted flowers and vegetables behind their classroom. Their teacher, Mr. David, showed them how to take care of the plants.",
            "Every morning, the students water the plants before class. They also remove weeds and clean the garden. After two weeks, the flowers began to grow. The students were very excited. They took photos and drew pictures of the plants in their notebooks.",
            "On Friday, the students gave some vegetables to the school canteen. The cook made a delicious soup for everyone. The students are happy because they can learn about nature and eat fresh food from their own garden.",
        ],
        "glossary": [
            ("project", "proyek"),
            ("plant (v)", "menanam"),
            ("take care of", "merawat"),
            ("weeds", "gulma / rumput liar"),
            ("excited", "bersemangat"),
            ("canteen", "kantin"),
            ("fresh", "segar"),
        ],
        "questions": [
            mcq("When did the students start the gardening project?", ["Last Monday", "Last Friday", "Last Sunday", "Yesterday"], "Last Monday", "The project started last Monday."),
            mcq("Where did they plant the flowers?", ["Behind the classroom", "In the library", "Near the office", "In the kitchen"], "Behind the classroom", "They planted flowers behind their classroom."),
            mcq("What do students do every morning?", ["Play football", "Water the plants", "Read newspapers", "Clean the library"], "Water the plants", "They water the plants before class."),
            mcq("What happened after two weeks?", ["The flowers began to grow", "The garden was closed", "The plants died", "The teacher left"], "The flowers began to grow", "After two weeks, the flowers began to grow."),
            mcq("What did the cook make?", ["Fried rice", "Delicious soup", "Fruit juice", "A cake"], "Delicious soup", "The cook made a delicious soup for everyone."),
        ],
    },
    "The Importance of Reading": {
        "level": "Intermediate",
        "paragraphs": [
            "Reading is an important activity that provides many benefits. It helps people gain knowledge, improve vocabulary, and develop critical thinking skills. Whether we read a novel, a newspaper, or an online article, our brain works actively to understand the message.",
            "Students who read regularly often understand information better and write more clearly. When they meet new words, they learn how those words are used in sentences. As a result, their vocabulary grows naturally, and they feel more confident when speaking or writing.",
            "Reading also allows people to explore different cultures and ideas. Through a book, a student in Indonesia can learn about life in Japan or travel to the past without leaving home. Moreover, reading before bedtime can help the mind relax, so many people sleep better.",
            "To build a reading habit, students can start with topics they enjoy. They should read for about fifteen minutes every day and slowly increase the time. Using a dictionary and writing short notes can also make reading more useful. With patience and practice, reading will become a pleasant daily routine.",
        ],
        "glossary": [
            ("benefit", "manfaat"),
            ("critical thinking", "berpikir kritis"),
            ("regularly", "secara teratur"),
            ("confident", "percaya diri"),
            ("explore", "menjelajahi"),
            ("habit", "kebiasaan"),
            ("relax", "bersantai / rileks"),
            ("patience", "kesabaran"),
        ],
        "questions": [
            mcq("What is one benefit of reading?", ["Improving vocabulary", "Reducing knowledge", "Avoiding communication", "Increasing confusion"], "Improving vocabulary", "Reading helps improve vocabulary."),
            mcq("What can regular reading help students do?", ["Forget information", "Understand information better", "Avoid studying", "Stop learning"], "Understand information better", "Regular reading improves understanding."),
            mcq("What can people explore through reading?", ["Different cultures and ideas", "Only mathematics", "Only sports", "Only advertisements"], "Different cultures and ideas", "Reading allows people to explore cultures and ideas."),
            mcq("How long should students read every day when they start a habit?", ["About fifteen minutes", "About five hours", "Only on weekends", "One minute"], "About fifteen minutes", "The passage suggests about fifteen minutes every day."),
            mcq("What can reading before bedtime help the mind do?", ["Relax", "Forget", "Worry", "Argue"], "Relax", "Reading before bedtime can help the mind relax."),
        ],
    },
    "Technology in Education": {
        "level": "Advanced",
        "paragraphs": [
            "Technology has transformed the way students access information and participate in learning activities. A few decades ago, learners depended mainly on textbooks and teachers as their primary sources of knowledge. Today, digital platforms, educational applications, and online resources provide opportunities for independent learning that extend far beyond the classroom walls.",
            "One significant advantage of technology is its flexibility. Students can review a lesson repeatedly, learn at their own pace, and collaborate with peers in different cities or even different countries. Moreover, interactive simulations and videos help clarify abstract concepts that are difficult to explain with words alone. Teachers, in turn, can monitor progress more efficiently and provide personalized feedback.",
            "However, technology should be used responsibly. The internet contains an overwhelming amount of information, and not all of it is accurate or reliable. Consequently, students need to evaluate information carefully, compare several sources, and avoid spreading misleading content. In addition, constant notifications and social media can become serious distractions that reduce concentration and productivity.",
            "Experts therefore argue that technology is not a replacement for good teachers but a tool that supports them. When combined with effective teaching methods, clear learning goals, and strong digital literacy, technology can support meaningful learning experiences. Ultimately, the success of educational technology depends less on the devices themselves and more on how wisely people choose to use them.",
        ],
        "glossary": [
            ("transform", "mengubah secara besar-besaran"),
            ("flexibility", "fleksibilitas"),
            ("collaborate", "berkolaborasi"),
            ("abstract", "abstrak"),
            ("reliable", "dapat diandalkan"),
            ("evaluate", "menilai / mengevaluasi"),
            ("distraction", "gangguan"),
            ("digital literacy", "literasi digital"),
            ("ultimately", "pada akhirnya"),
        ],
        "questions": [
            mcq("What has technology transformed?", ["The way students learn", "The school building", "The weather", "The school uniform"], "The way students learn", "Technology has transformed access to information and learning."),
            mcq("What should students do when using technology?", ["Avoid all information", "Evaluate information carefully", "Ignore teachers", "Use it without limits"], "Evaluate information carefully", "Students need to evaluate information carefully."),
            mcq("What problem of the internet is mentioned?", ["Not all information is accurate", "It is always too slow", "It has no information", "It is only for teachers"], "Not all information is accurate", "The internet contains information that is not always accurate or reliable."),
            mcq("According to experts, technology is _____.", ["a tool that supports teachers", "a replacement for teachers", "useless in class", "only for games"], "a tool that supports teachers", "Experts argue technology is a tool that supports good teachers."),
            mcq("What does the success of educational technology depend on?", ["How wisely people use it", "How expensive the devices are", "How many apps are installed", "How big the school is"], "How wisely people use it", "Success depends more on how wisely people use the devices."),
        ],
    },
}

# =====================================================
# DATA: LISTENING LAB (sesuai tingkat)
# =====================================================

listening_data = {
    "A Day at School": {
        "level": "Beginner",
        "script": (
            "Hello, my name is Anna. I am a student. "
            "I wake up at six o'clock every morning. "
            "I have breakfast with my family. "
            "Then, I go to school by bus. "
            "My favorite subject is English. "
            "After school, I do my homework and help my mother in the kitchen."
        ),
        "questions": [
            mcq("What is the speaker's name?", ["Anna", "Sarah", "Linda", "Maria"], "Anna", "The speaker introduces herself as Anna."),
            mcq("What time does Anna wake up?", ["Five o'clock", "Six o'clock", "Seven o'clock", "Eight o'clock"], "Six o'clock", "Anna wakes up at six o'clock.", keep_order=True),
            mcq("How does Anna go to school?", ["By car", "By bicycle", "By bus", "On foot"], "By bus", "Anna goes to school by bus."),
            mcq("What is Anna's favorite subject?", ["Math", "English", "Science", "Art"], "English", "Her favorite subject is English."),
            mcq("What does Anna do after school?", ["Does homework and helps her mother", "Plays football", "Watches TV all day", "Goes to the market"], "Does homework and helps her mother", "She does her homework and helps her mother in the kitchen."),
        ],
    },
    "A Visit to the Library": {
        "level": "Intermediate",
        "script": (
            "Yesterday, Daniel visited the city library with his friends. "
            "They arrived at nine in the morning. "
            "Daniel borrowed two science books and one history book. "
            "His friends read magazines in the reading area. "
            "They stayed there for two hours. "
            "Before going home, they thanked the librarian."
        ),
        "questions": [
            mcq("When did Daniel visit the library?", ["Yesterday", "Last week", "This morning", "Tomorrow"], "Yesterday", "Daniel visited the library yesterday."),
            mcq("How many books did Daniel borrow?", ["One", "Two", "Three", "Four"], "Three", "He borrowed two science books and one history book.", keep_order=True),
            mcq("What did his friends read?", ["Newspapers", "Magazines", "Comics", "Dictionaries"], "Magazines", "His friends read magazines."),
            mcq("How long did they stay in the library?", ["One hour", "Two hours", "Three hours", "All day"], "Two hours", "They stayed there for two hours.", keep_order=True),
            mcq("Who did they thank before going home?", ["The librarian", "The teacher", "The driver", "The principal"], "The librarian", "They thanked the librarian."),
        ],
    },
    "The Importance of Learning Languages": {
        "level": "Advanced",
        "script": (
            "Learning a foreign language offers several advantages. "
            "It allows individuals to communicate with people from "
            "different backgrounds and understand other cultures. "
            "Language learning can also improve memory and problem-solving "
            "skills. Although the process requires patience and practice, "
            "consistent effort can lead to significant progress."
        ),
        "questions": [
            mcq("What is one advantage of learning a foreign language?", ["Communicating with different people", "Avoiding other cultures", "Reducing memory", "Stopping communication"], "Communicating with different people", "Language learning helps people communicate with others."),
            mcq("Which skills can language learning improve?", ["Memory and problem-solving", "Driving and cooking", "Running and swimming", "Drawing and painting"], "Memory and problem-solving", "It can improve memory and problem-solving skills."),
            mcq("What does language learning require?", ["Patience and practice", "Money only", "Luck only", "No effort"], "Patience and practice", "Language learning requires patience and practice."),
            mcq("What can consistent effort lead to?", ["Significant progress", "Quick failure", "Less knowledge", "No change"], "Significant progress", "Consistent effort can lead to significant progress."),
            mcq("What can people understand better by learning a language?", ["Other cultures", "Only grammar books", "Only music", "Nothing new"], "Other cultures", "They can understand other cultures."),
        ],
    },
}

# =====================================================
# DATA: ENGLISH CHALLENGE (4 tantangan x 10 soal)
# =====================================================

challenge_data = {
    "Vocabulary Challenge": {
        "icon": "📚",
        "desc": "Test your knowledge of English words and their meanings.",
        "questions": [
            mcq("Choose the correct meaning of 'Brave'.", ["Berani", "Malas", "Sedih", "Lelah"], "Berani", "Brave means berani."),
            mcq("What is the English word for 'Lingkungan'?", ["Environment", "Education", "Entertainment", "Experience"], "Environment", "Lingkungan means environment."),
            mcq("What does 'Improve' mean?", ["Menghilangkan", "Meningkatkan", "Melupakan", "Menghentikan"], "Meningkatkan", "Improve means meningkatkan."),
            mcq("What does 'Delicious' mean?", ["Lezat", "Pahit", "Dingin", "Busuk"], "Lezat", "Delicious means lezat."),
            mcq("What is the English word for 'Pengalaman'?", ["Experience", "Exercise", "Example", "Exam"], "Experience", "Pengalaman means experience."),
            mcq("What does 'Borrow' mean?", ["Meminjam", "Membeli", "Menjual", "Mencuri"], "Meminjam", "Borrow means meminjam."),
            mcq("What does 'Dangerous' mean?", ["Berbahaya", "Menarik", "Mudah", "Bersih"], "Berbahaya", "Dangerous means berbahaya."),
            mcq("What is the English word for 'Kesehatan'?", ["Health", "Hospital", "Happy", "Hungry"], "Health", "Kesehatan means health."),
            mcq("What does 'Achieve' mean?", ["Mencapai", "Menjatuhkan", "Menyembunyikan", "Menunda"], "Mencapai", "Achieve means mencapai."),
            mcq("What is the English word for 'Persahabatan'?", ["Friendship", "Family", "Freedom", "Future"], "Friendship", "Persahabatan means friendship."),
        ],
    },
    "Grammar Challenge": {
        "icon": "✏️",
        "desc": "Choose the correct grammatical form to complete each sentence.",
        "questions": [
            mcq("My mother _____ delicious food.", ["cook", "cooks", "cooking", "cooked"], "cooks", "My mother is third-person singular, so use cooks."),
            mcq("We _____ watching a movie now.", ["am", "is", "are", "be"], "are", "We is followed by are in Present Continuous."),
            mcq("She _____ her homework last night.", ["finish", "finishes", "finished", "finishing"], "finished", "Last night indicates Simple Past Tense."),
            mcq("_____ you like pizza?", ["Do", "Does", "Is", "Are"], "Do", "Use do with you in Simple Present questions."),
            mcq("He did not _____ to school yesterday.", ["go", "goes", "went", "going"], "go", "After did not, use the base verb (Verb 1)."),
            mcq("The children _____ in the garden now.", ["play", "plays", "are playing", "played"], "are playing", "'Now' signals Present Continuous: are + verb-ing."),
            mcq("My father _____ to work by car every day.", ["go", "goes", "going", "went"], "goes", "My father = he, so the verb takes -es."),
            mcq("Yesterday, we _____ to the beach.", ["go", "goes", "went", "gone"], "went", "Went is the Simple Past of go."),
            mcq("There _____ many books on the table.", ["is", "are", "am", "be"], "are", "Many books is plural, so use there are."),
            mcq("My brother and I _____ students.", ["is", "am", "are", "be"], "are", "Two subjects joined by 'and' take are."),
        ],
    },
    "Sentence Challenge": {
        "icon": "🧱",
        "desc": "Identify the correct English sentence.",
        "questions": [
            mcq("Choose the correct sentence.", ["She likes reading books.", "She like reading books.", "She liking books read.", "She books reading like."], "She likes reading books.", "The correct sentence uses She + likes + object."),
            mcq("Choose the correct sentence.", ["They is happy.", "They are happy.", "They am happy.", "They be happy."], "They are happy.", "They is followed by are."),
            mcq("Choose the correct sentence.", ["I goes to school.", "I going school.", "I go to school.", "I gone to school."], "I go to school.", "I uses the base verb go in Simple Present."),
            mcq("Choose the correct question.", ["Where does he live?", "Where he lives?", "Where does he lives?", "Where do he live?"], "Where does he live?", "Use does + subject + base verb."),
            mcq("Choose the correct sentence.", ["We are not late.", "We not are late.", "We are no late.", "We does not late."], "We are not late.", "Negative: subject + are + not."),
            mcq("Choose the correct sentence.", ["She did not eat breakfast.", "She did not ate breakfast.", "She not eat breakfast.", "She does not ate breakfast."], "She did not eat breakfast.", "After did not, use Verb 1."),
            mcq("Choose the correct sentence.", ["My sister is washing the dishes.", "My sister washing the dishes.", "My sister is wash the dishes.", "My sister are washing the dishes."], "My sister is washing the dishes.", "Present Continuous: is + verb-ing."),
            mcq("Choose the correct sentence.", ["There are three cats in the garden.", "There is three cats in the garden.", "There are three cat in the garden.", "There three cats are in the garden."], "There are three cats in the garden.", "Plural noun: there are + plural noun."),
            mcq("Choose the correct sentence.", ["I have an umbrella.", "I have a umbrella.", "I has an umbrella.", "I have umbrella an."], "I have an umbrella.", "Umbrella starts with a vowel sound, so use an."),
            mcq("Choose the correct sentence.", ["He doesn't like spicy food.", "He don't like spicy food.", "He doesn't likes spicy food.", "He not like spicy food."], "He doesn't like spicy food.", "He + doesn't + base verb."),
        ],
    },
    "Word Power (Synonym & Antonym)": {
        "icon": "⚡",
        "desc": "Find words with similar or opposite meanings.",
        "questions": [
            mcq("Choose the synonym (same meaning) of 'big'.", ["Large", "Tiny", "Thin", "Slow"], "Large", "Big and large have similar meanings."),
            mcq("Choose the antonym (opposite) of 'hot'.", ["Cold", "Warm", "Sunny", "Dry"], "Cold", "Hot is the opposite of cold."),
            mcq("Choose the synonym of 'happy'.", ["Glad", "Angry", "Tired", "Afraid"], "Glad", "Happy and glad have similar meanings."),
            mcq("Choose the antonym of 'early'.", ["Late", "Soon", "Fast", "Quick"], "Late", "Early is the opposite of late."),
            mcq("Choose the synonym of 'begin'.", ["Start", "Finish", "Stop", "Leave"], "Start", "Begin and start have similar meanings."),
            mcq("Choose the antonym of 'difficult'.", ["Easy", "Hard", "Heavy", "Long"], "Easy", "Difficult is the opposite of easy."),
            mcq("Choose the synonym of 'quick'.", ["Fast", "Slow", "Late", "Weak"], "Fast", "Quick and fast have similar meanings."),
            mcq("Choose the antonym of 'strong'.", ["Weak", "Tall", "Brave", "Hungry"], "Weak", "Strong is the opposite of weak."),
            mcq("Choose the synonym of 'smart'.", ["Intelligent", "Lazy", "Quiet", "Careless"], "Intelligent", "Smart and intelligent have similar meanings."),
            mcq("Choose the antonym of 'always'.", ["Never", "Often", "Usually", "Sometimes"], "Never", "Always is the opposite of never."),
        ],
    },
}

# =====================================================
# PROGRESS TRACKING
# =====================================================

LEVELS = [
    (0, "Beginner Explorer", "🌱"),
    (50, "Rising Learner", "🌿"),
    (150, "Skilled Speaker", "🌳"),
    (300, "English Master", "🏆"),
]


def new_progress():
    return {"attempts": 0, "correct": 0, "by_module": {}}


def record_progress(progress, module, is_correct):
    by_module = {k: list(v) for k, v in progress["by_module"].items()}
    attempts, correct = by_module.get(module, [0, 0])
    by_module[module] = [attempts + 1, correct + (1 if is_correct else 0)]
    return {
        "attempts": progress["attempts"] + 1,
        "correct": progress["correct"] + (1 if is_correct else 0),
        "by_module": by_module,
    }


def progress_report(progress):
    attempts = progress["attempts"]
    correct = progress["correct"]
    wrong = attempts - correct
    accuracy = round(correct / attempts * 100) if attempts else 0
    xp = correct * 10

    level_idx = 0
    for i, (need, _, _) in enumerate(LEVELS):
        if xp >= need:
            level_idx = i
    _, level_name, level_icon = LEVELS[level_idx]
    if level_idx < len(LEVELS) - 1:
        next_need = LEVELS[level_idx + 1][0]
        base = LEVELS[level_idx][0]
        xp_pct = round((xp - base) / (next_need - base) * 100)
        xp_hint = f"{next_need - xp} XP to the next level"
    else:
        xp_pct = 100
        xp_hint = "Maximum level reached!"

    if attempts == 0:
        message = "Start your English learning journey! Try a quiz now."
    elif accuracy >= 80:
        message = "Excellent work! Keep up the great learning!"
    elif accuracy >= 60:
        message = "Good progress! Keep practicing!"
    else:
        message = "Keep learning! Every practice helps you improve."

    if progress["by_module"]:
        rows = ""
        for name, (a, c) in progress["by_module"].items():
            acc = round(c / a * 100) if a else 0
            rows += (
                '<div class="module-row">'
                f'<div class="module-name">{esc(name)}</div>'
                f'<div class="track small"><div class="fill" style="width:{acc}%"></div></div>'
                f'<div class="module-score">{c}/{a} · {acc}%</div>'
                "</div>"
            )
    else:
        rows = '<p class="muted">No activity yet. Answer some questions and come back here!</p>'

    return f"""
<div class="progress-wrap">
  <div class="level-card">
    <div class="level-icon">{level_icon}</div>
    <div class="level-body">
      <div class="level-label">Your level</div>
      <div class="level-name">{level_name}</div>
      <div class="track"><div class="fill gold" style="width:{xp_pct}%"></div></div>
      <div class="level-hint">⭐ {xp} XP · {xp_hint}</div>
    </div>
  </div>
  <div class="stat-grid">
    <div class="stat-card"><div class="stat-num">{attempts}</div><div class="stat-label">Total Attempts</div></div>
    <div class="stat-card ok"><div class="stat-num">{correct}</div><div class="stat-label">Correct</div></div>
    <div class="stat-card bad"><div class="stat-num">{wrong}</div><div class="stat-label">Incorrect</div></div>
    <div class="stat-card acc"><div class="stat-num">{accuracy}%</div><div class="stat-label">Accuracy</div></div>
  </div>
  <h3>📈 Progress by Activity</h3>
  {rows}
  <div class="message-card">💬 {message}</div>
</div>
"""


# =====================================================
# QUIZ ENGINE (dipakai semua kuis)
# =====================================================


def empty_session():
    return {
        "bank": [],
        "index": 0,
        "score": 0,
        "answered": False,
        "finished": False,
        "module": "",
        "challenge": False,
        "points": 0,
        "streak": 0,
        "best_streak": 0,
        "missed": [],
    }


def new_session(bank, module, challenge=False, shuffle_questions=True):
    items = [dict(q) for q in bank]
    if shuffle_questions:
        random.shuffle(items)
    for q in items:
        if not q.get("keep_order"):
            q["choices"] = random.sample(q["choices"], len(q["choices"]))
    s = empty_session()
    s.update({"bank": items, "module": module, "challenge": challenge})
    return s


def status_html(s):
    n = len(s["bank"])
    if not n:
        return ""
    done = s["index"] + (1 if s["answered"] else 0)
    pct = round(done / n * 100)
    chips = f'<span class="chip chip-score">⭐ Score: {s["score"]}/{n}</span>'
    if s["challenge"]:
        chips += f'<span class="chip chip-streak">🔥 Streak: {s["streak"]}</span>'
        chips += f'<span class="chip chip-points">🏆 {s["points"]} pts</span>'
    return (
        '<div class="status-card">'
        '<div class="status-top">'
        f'<span class="status-q">Question {min(s["index"] + 1, n)} of {n}</span>'
        f'<div class="chips">{chips}</div>'
        "</div>"
        f'<div class="track"><div class="fill" style="width:{pct}%"></div></div>'
        "</div>"
    )


def question_html(s):
    if not s["bank"]:
        return '<div class="question-card"><div class="q-text">Loading questions…</div></div>'
    q = s["bank"][s["index"]]
    return (
        '<div class="question-card">'
        f'<div class="q-label">Question {s["index"] + 1}</div>'
        f'<div class="q-text">{esc(q["q"])}</div>'
        "</div>"
    )


def feedback_html(kind, body):
    icons = {"ok": "✅", "bad": "❌", "warn": "⚠️"}
    return f'<div class="feedback {kind}"><span class="fb-icon">{icons[kind]}</span><div>{body}</div></div>'


def result_html(s):
    n = len(s["bank"])
    score = s["score"]
    pct = round(score / n * 100) if n else 0
    if pct >= 90:
        stars, msg = "⭐⭐⭐", "Outstanding! You really know this topic."
    elif pct >= 70:
        stars, msg = "⭐⭐", "Great job! Just a little more practice."
    elif pct >= 40:
        stars, msg = "⭐", "Good effort! Review the material and try again."
    else:
        stars, msg = "🎯", "Don't give up! Study the material and try again."

    extra = ""
    if s["challenge"]:
        if pct >= 90:
            rank = "🥇 Gold Rank"
        elif pct >= 70:
            rank = "🥈 Silver Rank"
        elif pct >= 50:
            rank = "🥉 Bronze Rank"
        else:
            rank = "🎯 Keep Training"
        extra = (
            '<div class="result-extra">'
            f'<span class="chip chip-points">{rank}</span>'
            f'<span class="chip chip-points">🏆 {s["points"]} points</span>'
            f'<span class="chip chip-streak">🔥 Best streak: {s["best_streak"]}</span>'
            "</div>"
        )

    review = ""
    if s["missed"]:
        items = "".join(
            f'<li>{esc(q)} → <b>{esc(a)}</b></li>' for q, a in s["missed"]
        )
        review = f'<div class="review"><h4>📝 Review these questions</h4><ul>{items}</ul></div>'
    else:
        review = '<div class="review ok-review">🎉 Perfect! No mistakes to review.</div>'

    return f"""
<div class="result-card">
  <div class="result-stars">{stars}</div>
  <h2>Quiz Completed!</h2>
  <div class="result-score">{score}<span>/{n}</span></div>
  <div class="result-pct">Final result: <b>{pct}/100</b></div>
  <p>{msg}</p>
  {extra}
  {review}
  <p class="muted">Press <b>Restart</b> to try again with shuffled questions.</p>
</div>
"""


def _buttons(s):
    if s["finished"]:
        return False, False
    if s["answered"]:
        return False, True
    return True, False


def _current_choices(s):
    if not s["bank"]:
        return []
    return s["bank"][s["index"]]["choices"]


def _pack(s, feedback="", result="", answer_update=None):
    submit_on, next_on = _buttons(s)
    if answer_update is None:
        answer_update = gr.update()
    return (
        s,
        status_html(s),
        question_html(s),
        answer_update,
        feedback,
        result,
        gr.update(interactive=submit_on),
        gr.update(interactive=next_on),
    )


def _fresh_answer(s):
    return gr.update(choices=_current_choices(s), value=None, interactive=True)


def submit_answer(s, selected, progress):
    if not s["bank"]:
        return _pack(s, feedback_html("warn", "Questions are still loading. Please wait a moment.")) + (progress,)

    if s["finished"]:
        return _pack(s, feedback_html("warn", "This quiz is finished. Press Restart to play again.")) + (progress,)

    if s["answered"]:
        return _pack(s, feedback_html("warn", "You already answered. Click <b>Next Question</b>.")) + (progress,)

    if not selected:
        return _pack(s, feedback_html("warn", "Please select an answer first.")) + (progress,)

    s = dict(s)
    q = s["bank"][s["index"]]
    correct = selected == q["answer"]
    s["answered"] = True

    if correct:
        s["score"] += 1
        s["streak"] += 1
        s["best_streak"] = max(s["best_streak"], s["streak"])
        body = f"<b>Correct! Well done!</b><br>{esc(q['explanation'])}"
        if s["challenge"]:
            pts = 10 + min(s["streak"] - 1, 4) * 2
            s["points"] += pts
            body += f' <span class="pts">+{pts} pts</span>'
        feedback = feedback_html("ok", body)
    else:
        s["streak"] = 0
        s["missed"] = list(s["missed"]) + [(q["q"], q["answer"])]
        body = (
            f"<b>Not quite.</b> The correct answer is <b>{esc(q['answer'])}</b>."
            f"<br>{esc(q['explanation'])}"
        )
        feedback = feedback_html("bad", body)

    result = ""
    if s["index"] == len(s["bank"]) - 1:
        s["finished"] = True
        result = result_html(s)

    new_progress_state = record_progress(progress, s["module"], correct)
    return _pack(s, feedback, result, gr.update(interactive=False)) + (new_progress_state,)


def next_question(s):
    if not s["bank"]:
        return _pack(s)
    if s["finished"]:
        return _pack(s, result=result_html(s))
    if not s["answered"]:
        return _pack(s, feedback_html("warn", "Please answer this question first."))
    s = dict(s)
    s["index"] += 1
    s["answered"] = False
    return _pack(s, answer_update=_fresh_answer(s))


def build_quiz(module, bank_getter, progress_state, selector=None,
               challenge=False, shuffle_questions=True):
    """Membangun komponen kuis lengkap + semua event-nya.

    module        : nama aktivitas (str) atau fungsi(selector_value) -> str
    bank_getter   : fungsi yang mengembalikan daftar soal
    selector      : komponen Dropdown (opsional) yang menentukan bank soal
    """
    session = gr.State(empty_session())
    status = gr.HTML()
    question = gr.HTML()
    answer = gr.Radio(choices=[], label="Choose your answer", elem_classes="quiz-radio")
    feedback = gr.HTML()
    with gr.Row():
        submit_btn = gr.Button("✅ Submit Answer", variant="primary", scale=3)
        next_btn = gr.Button("Next Question ➡️", scale=3)
        restart_btn = gr.Button("🔄 Restart", scale=2)
    result = gr.HTML()

    outputs = [session, status, question, answer, feedback, result, submit_btn, next_btn]

    def start(*args):
        bank = bank_getter(*args)
        name = module(*args) if callable(module) else module
        s = new_session(bank, name, challenge, shuffle_questions)
        return _pack(s, answer_update=_fresh_answer(s))

    in_sel = [selector] if selector is not None else []

    submit_btn.click(
        fn=submit_answer,
        inputs=[session, answer, progress_state],
        outputs=outputs + [progress_state],
    )
    next_btn.click(fn=next_question, inputs=[session], outputs=outputs)
    restart_btn.click(fn=start, inputs=in_sel, outputs=outputs)

    return {"outputs": outputs, "start": start, "inputs": in_sel}


# =====================================================
# HTML BUILDERS
# =====================================================


def page_header(icon, title, subtitle):
    return (
        '<div class="page-header">'
        f'<div class="page-icon">{icon}</div>'
        f'<div><h1>{esc(title)}</h1><p>{esc(subtitle)}</p></div>'
        "</div>"
    )


def badge(level):
    return f'<span class="level-badge level-{level.lower()}">{esc(level)}</span>'


def vocab_html(category, hide_meaning=False):
    words = vocabulary_data[category]
    cards = ""
    for i, (word, meaning, example) in enumerate(words, 1):
        cards += (
            '<div class="vocab-card">'
            f'<div class="vocab-num">{i:02d}</div>'
            f'<div class="vocab-word">{esc(word)}</div>'
            f'<div class="vocab-meaning">🇮🇩 {esc(meaning)}</div>'
            f'<div class="vocab-example">“{esc(example)}”</div>'
            "</div>"
        )
    cls = "vocab-grid hide-meaning" if hide_meaning else "vocab-grid"
    icon = category_icons.get(category, "📘")
    return (
        '<div class="section-head">'
        f'<span class="section-icon">{icon}</span>'
        f'<div><h2>{esc(category)}</h2><p>{len(words)} words in this category</p></div>'
        "</div>"
        f'<div class="{cls}">{cards}</div>'
    )


def reading_html(title):
    data = reading_data[title]
    paragraphs = "".join(f"<p>{esc(p)}</p>" for p in data["paragraphs"])
    total_words = sum(len(p.split()) for p in data["paragraphs"])
    return (
        '<div class="passage-card">'
        f'<div class="passage-meta">{badge(data["level"])}<span>📖 {total_words} words</span></div>'
        f"<h2>{esc(title)}</h2>{paragraphs}"
        "</div>"
    )


def glossary_md(title):
    rows = "\n".join(f"| **{w}** | {m} |" for w, m in reading_data[title]["glossary"])
    return "| Word | Arti |\n|---|---|\n" + rows


def listening_level_html(title):
    data = listening_data[title]
    words = len(data["script"].split())
    return (
        '<div class="passage-meta">'
        f'{badge(data["level"])}<span>🎧 {words} words · {len(data["questions"])} questions</span>'
        "</div>"
    )


def challenge_info_html(name):
    data = challenge_data[name]
    return (
        '<div class="challenge-info">'
        f'<div class="challenge-icon">{data["icon"]}</div>'
        f'<div><h3>{esc(name)}</h3><p>{esc(data["desc"])}</p>'
        f'<p class="muted">{len(data["questions"])} questions · +10 points per correct answer · '
        "build a streak for bonus points!</p></div>"
        "</div>"
    )


# =====================================================
# JAVASCRIPT UNTUK AUDIO (Web Speech API)
# =====================================================

LISTENING_SCRIPTS = {title: d["script"] for title, d in listening_data.items()}

JS_PLAY = """
(title, speed) => {
  const scripts = __SCRIPTS__;
  const text = scripts[title];
  if (!text) { return; }
  if (!('speechSynthesis' in window)) {
    alert('Your browser does not support audio playback. Please use Chrome, Edge, or Safari, or read the transcript.');
    return;
  }
  const synth = window.speechSynthesis;
  synth.cancel();
  let started = false;
  const speakAll = () => {
    if (started) { return; }
    started = true;
    const voices = synth.getVoices();
    const voice = voices.find(v => v.lang === 'en-US') || voices.find(v => v.lang && v.lang.toLowerCase().startsWith('en'));
    const sentences = text.match(/[^.!?]+[.!?]*/g) || [text];
    sentences.forEach(sentence => {
      const u = new SpeechSynthesisUtterance(sentence.trim());
      u.lang = 'en-US';
      u.rate = Number(speed) || 0.85;
      if (voice) { u.voice = voice; }
      synth.speak(u);
    });
  };
  setTimeout(() => {
    if (synth.getVoices().length === 0) {
      synth.onvoiceschanged = () => { synth.onvoiceschanged = null; speakAll(); };
      setTimeout(speakAll, 600);
    } else {
      speakAll();
    }
  }, 150);
}
""".replace("__SCRIPTS__", json.dumps(LISTENING_SCRIPTS))

JS_PAUSE = "() => { if ('speechSynthesis' in window) { window.speechSynthesis.pause(); } }"
JS_RESUME = "() => { if ('speechSynthesis' in window) { window.speechSynthesis.resume(); } }"
JS_STOP = "() => { if ('speechSynthesis' in window) { window.speechSynthesis.cancel(); } }"

# =====================================================
# DESIGN (CSS)
# =====================================================

custom_css = """
:root {
    --eq-primary: #0F766E;
    --eq-primary-dark: #115E59;
    --eq-primary-light: #CCFBF1;
    --eq-accent: #F59E0B;
    --eq-accent-light: #FEF3C7;
    --eq-bg: #F0F7F4;
    --eq-card: #FFFFFF;
    --eq-ink: #1F2937;
    --eq-muted: #6B7280;
    --eq-border: #D5E8E2;
    --eq-ok: #15803D;
    --eq-ok-bg: #DCFCE7;
    --eq-bad: #B91C1C;
    --eq-bad-bg: #FEE2E2;
    --eq-warn-bg: #FEF3C7;
}

.gradio-container {
    background: linear-gradient(180deg, #E6F4EF 0%, #F8FBF9 45%, #FFF9EC 100%) !important;
    font-family: "Segoe UI", "Poppins", system-ui, -apple-system, Arial, sans-serif !important;
    font-size: 16px;
    max-width: 1100px !important;
    margin: 0 auto !important;
}

.gradio-container h1, .gradio-container h2, .gradio-container h3, .gradio-container h4 {
    color: var(--eq-primary-dark);
}

.gradio-container .prose { font-size: 16.5px; line-height: 1.7; }
.gradio-container .prose table { width: 100%; border-collapse: collapse; margin: 12px 0; }
.gradio-container .prose th { background: var(--eq-primary); color: #fff; padding: 10px 12px; }
.gradio-container .prose td { padding: 9px 12px; border: 1px solid var(--eq-border); background: #fff; }
.gradio-container .prose blockquote {
    background: var(--eq-accent-light); border-left: 5px solid var(--eq-accent);
    padding: 10px 16px; border-radius: 8px; margin: 12px 0;
}

/* ---------- Tabs ---------- */
.tab-nav, div[role="tablist"] { gap: 4px; border-bottom: 2px solid var(--eq-border) !important; }
.tab-nav button, button[role="tab"] {
    font-size: 15.5px !important; font-weight: 600 !important; padding: 10px 14px !important;
    color: var(--eq-muted) !important; border-radius: 10px 10px 0 0 !important;
}
.tab-nav button.selected, button[role="tab"][aria-selected="true"] {
    color: var(--eq-primary-dark) !important; background: #fff !important;
    border-bottom: 3px solid var(--eq-accent) !important;
}

/* ---------- Hero ---------- */
.hero {
    background: linear-gradient(120deg, #0F766E 0%, #14A38B 55%, #34D399 100%);
    color: #fff; padding: 34px 38px; border-radius: 22px; margin: 6px 0 18px;
    position: relative; overflow: hidden; box-shadow: 0 10px 30px rgba(15,118,110,.25);
}
.hero::after {
    content: "🎓"; position: absolute; right: 28px; top: 8px; font-size: 110px; opacity: .18;
}
.hero h1 { color: #fff !important; font-size: 38px; margin: 0 0 8px; }
.hero p { color: #ECFDF5; font-size: 18px; margin: 4px 0; }
.hero-stats { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 18px; }
.hero-stat {
    background: rgba(255,255,255,.18); border: 1px solid rgba(255,255,255,.35);
    border-radius: 14px; padding: 10px 18px; text-align: center; backdrop-filter: blur(4px);
}
.hero-stat b { display: block; font-size: 24px; color: #fff; }
.hero-stat span { font-size: 13px; color: #D1FAE5; }

/* ---------- Page header ---------- */
.page-header {
    display: flex; align-items: center; gap: 16px; background: #fff;
    border: 1px solid var(--eq-border); border-left: 6px solid var(--eq-primary);
    border-radius: 16px; padding: 16px 20px; margin-bottom: 14px;
    box-shadow: 0 3px 12px rgba(15,118,110,.08);
}
.page-icon {
    font-size: 36px; width: 62px; height: 62px; border-radius: 16px; display: flex;
    align-items: center; justify-content: center; background: var(--eq-primary-light);
}
.page-header h1 { margin: 0; font-size: 26px; }
.page-header p { margin: 2px 0 0; color: var(--eq-muted); font-size: 15px; }

/* ---------- Home feature buttons ---------- */
.feature-btn {
    white-space: pre-line !important; min-height: 92px !important; text-align: left !important;
    background: #fff !important; border: 1px solid var(--eq-border) !important;
    border-radius: 16px !important; font-size: 16px !important; line-height: 1.4 !important;
    box-shadow: 0 3px 10px rgba(15,118,110,.08); transition: all .2s; color: var(--eq-ink) !important;
}
.feature-btn:hover {
    transform: translateY(-3px); border-color: var(--eq-primary) !important;
    box-shadow: 0 8px 20px rgba(15,118,110,.18);
}
.step-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin: 10px 0 18px; }
.step-card {
    background: #fff; border: 1px solid var(--eq-border); border-radius: 16px; padding: 16px 18px;
}
.step-card .num {
    display: inline-flex; width: 32px; height: 32px; border-radius: 50%; background: var(--eq-accent);
    color: #fff; font-weight: 700; align-items: center; justify-content: center; margin-bottom: 8px;
}
.step-card h4 { margin: 0 0 4px; }
.step-card p { margin: 0; color: var(--eq-muted); font-size: 14.5px; }

/* ---------- Vocabulary ---------- */
.section-head { display: flex; align-items: center; gap: 14px; margin: 6px 0 14px; }
.section-icon { font-size: 34px; }
.section-head h2 { margin: 0; }
.section-head p { margin: 0; color: var(--eq-muted); }
.vocab-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 14px; }
.vocab-card {
    background: #fff; border: 1px solid var(--eq-border); border-radius: 16px; padding: 16px 18px;
    position: relative; box-shadow: 0 3px 10px rgba(15,118,110,.07); transition: all .2s;
}
.vocab-card:hover { transform: translateY(-3px); border-color: var(--eq-primary); box-shadow: 0 8px 18px rgba(15,118,110,.15); }
.vocab-num { position: absolute; top: 10px; right: 14px; font-size: 13px; color: #B6CFC8; font-weight: 700; }
.vocab-word { font-size: 22px; font-weight: 800; color: var(--eq-primary-dark); }
.vocab-meaning { font-size: 17px; font-weight: 600; margin: 4px 0 8px; color: #B45309; transition: filter .2s; }
.vocab-example { font-size: 14.5px; font-style: italic; color: var(--eq-muted); border-top: 1px dashed var(--eq-border); padding-top: 8px; }
.hide-meaning .vocab-meaning { filter: blur(7px); cursor: pointer; user-select: none; }
.hide-meaning .vocab-card:hover .vocab-meaning { filter: none; }

/* ---------- Quiz ---------- */
.status-card {
    background: #fff; border: 1px solid var(--eq-border); border-radius: 16px; padding: 14px 18px; margin-bottom: 10px;
}
.status-top { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.status-q { font-weight: 700; color: var(--eq-primary-dark); font-size: 16px; }
.chips { display: flex; gap: 8px; flex-wrap: wrap; }
.chip { padding: 5px 12px; border-radius: 999px; font-weight: 700; font-size: 14px; }
.chip-score { background: var(--eq-accent-light); color: #92400E; }
.chip-streak { background: #FFEDD5; color: #C2410C; }
.chip-points { background: var(--eq-primary-light); color: var(--eq-primary-dark); }
.track { background: #E5EFEB; border-radius: 999px; height: 12px; overflow: hidden; }
.track.small { height: 9px; }
.fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #0F766E, #34D399); transition: width .4s ease; }
.fill.gold { background: linear-gradient(90deg, #F59E0B, #FCD34D); }

.question-card {
    background: linear-gradient(135deg, #FFFFFF, #F0FDFA); border: 1px solid var(--eq-border);
    border-radius: 18px; padding: 20px 24px; margin-bottom: 10px; box-shadow: 0 4px 14px rgba(15,118,110,.08);
}
.q-label { color: var(--eq-accent); font-weight: 800; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
.q-text { font-size: 22px; font-weight: 700; color: var(--eq-ink); line-height: 1.45; margin-top: 4px; }

.quiz-radio .wrap label, .quiz-radio label.svelte-1mhtq7j {
    background: #fff !important; border: 2px solid var(--eq-border) !important; border-radius: 12px !important;
    padding: 13px 16px !important; font-size: 17px !important; margin-bottom: 8px; transition: all .15s; cursor: pointer;
}
.quiz-radio .wrap label:hover { border-color: var(--eq-primary) !important; background: #F0FDFA !important; }
.quiz-radio .wrap label.selected { border-color: var(--eq-primary) !important; background: var(--eq-primary-light) !important; }
.quiz-radio span { font-size: 17px !important; }

.feedback {
    display: flex; gap: 12px; align-items: flex-start; padding: 14px 18px; border-radius: 14px;
    font-size: 16px; line-height: 1.55; margin: 6px 0;
}
.feedback.ok { background: var(--eq-ok-bg); border: 1px solid #86EFAC; color: #14532D; }
.feedback.bad { background: var(--eq-bad-bg); border: 1px solid #FCA5A5; color: #7F1D1D; }
.feedback.warn { background: var(--eq-warn-bg); border: 1px solid #FCD34D; color: #78350F; }
.fb-icon { font-size: 22px; }
.pts { background: #fff; color: var(--eq-ok); font-weight: 800; padding: 2px 10px; border-radius: 999px; margin-left: 6px; }

.result-card {
    background: #fff; border: 2px solid var(--eq-primary); border-radius: 22px; padding: 26px 30px;
    text-align: center; margin: 14px 0; box-shadow: 0 10px 28px rgba(15,118,110,.18);
}
.result-stars { font-size: 38px; }
.result-card h2 { margin: 4px 0; }
.result-score { font-size: 60px; font-weight: 900; color: var(--eq-primary); line-height: 1.1; }
.result-score span { font-size: 28px; color: var(--eq-muted); }
.result-pct { font-size: 18px; margin-bottom: 6px; }
.result-extra { display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; margin: 10px 0; }
.review { text-align: left; background: #FFF7ED; border: 1px solid #FED7AA; border-radius: 14px; padding: 12px 18px; margin: 12px 0; }
.review h4 { margin: 0 0 6px; color: #9A3412; }
.review ul { margin: 0; padding-left: 20px; }
.ok-review { background: var(--eq-ok-bg); border-color: #86EFAC; color: #14532D; text-align: center; font-weight: 700; }
.muted { color: var(--eq-muted); font-size: 14.5px; }

/* ---------- Buttons ---------- */
button.primary, .primary {
    background: linear-gradient(135deg, #0F766E, #14A38B) !important; color: #fff !important;
    border: none !important; font-weight: 700 !important; font-size: 16px !important;
    border-radius: 12px !important; box-shadow: 0 4px 12px rgba(15,118,110,.3);
}
button.primary:hover { filter: brightness(1.08); transform: translateY(-1px); }
button.secondary {
    background: #fff !important; color: var(--eq-primary-dark) !important; border: 2px solid var(--eq-border) !important;
    font-weight: 600 !important; font-size: 15.5px !important; border-radius: 12px !important;
}
button.secondary:hover { border-color: var(--eq-primary) !important; background: #F0FDFA !important; }
button:disabled { opacity: .45 !important; cursor: not-allowed !important; transform: none !important; }

/* ---------- Reading / Listening ---------- */
.level-badge { display: inline-block; padding: 4px 14px; border-radius: 999px; font-weight: 800; font-size: 13px; }
.level-beginner { background: #DCFCE7; color: #166534; }
.level-intermediate { background: #FEF3C7; color: #92400E; }
.level-advanced { background: #FEE2E2; color: #991B1B; }
.passage-meta { display: flex; align-items: center; gap: 12px; color: var(--eq-muted); font-size: 14.5px; margin-bottom: 6px; }
.passage-card {
    background: #fff; border: 1px solid var(--eq-border); border-radius: 18px; padding: 22px 26px;
    box-shadow: 0 4px 14px rgba(15,118,110,.08);
}
.passage-card h2 { margin: 6px 0 12px; }
.passage-card p { font-size: 17.5px; line-height: 1.85; color: #263238; margin: 0 0 12px; }

.audio-card {
    display: flex; gap: 16px; align-items: center; background: linear-gradient(120deg, #FFFFFF, #ECFDF5);
    border: 1px solid var(--eq-border); border-radius: 18px; padding: 18px 22px; margin: 10px 0;
}
.audio-icon { font-size: 44px; width: 74px; height: 74px; border-radius: 50%; background: var(--eq-primary-light); display: flex; align-items: center; justify-content: center; }
.audio-card h3 { margin: 0 0 4px; }
.audio-card p { margin: 0; color: var(--eq-muted); }

/* ---------- Challenge ---------- */
.challenge-info {
    display: flex; gap: 16px; align-items: center; background: linear-gradient(120deg, #FFFBEB, #FFFFFF);
    border: 1px solid #FDE68A; border-radius: 18px; padding: 16px 22px; margin: 10px 0;
}
.challenge-icon { font-size: 44px; }
.challenge-info h3 { margin: 0 0 2px; }
.challenge-info p { margin: 2px 0; }

/* ---------- Progress ---------- */
.level-card {
    display: flex; gap: 18px; align-items: center; background: linear-gradient(120deg, #0F766E, #14A38B);
    color: #fff; border-radius: 20px; padding: 20px 26px; margin-bottom: 14px;
}
.level-icon { font-size: 56px; }
.level-body { flex: 1; }
.level-label { font-size: 13px; text-transform: uppercase; letter-spacing: .1em; opacity: .85; }
.level-name { font-size: 28px; font-weight: 800; margin-bottom: 8px; }
.level-hint { font-size: 14px; margin-top: 6px; opacity: .9; }
.stat-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 12px; margin-bottom: 16px; }
.stat-card { background: #fff; border: 1px solid var(--eq-border); border-radius: 16px; padding: 16px; text-align: center; }
.stat-num { font-size: 34px; font-weight: 900; color: var(--eq-primary-dark); }
.stat-label { color: var(--eq-muted); font-size: 14px; }
.stat-card.ok .stat-num { color: var(--eq-ok); }
.stat-card.bad .stat-num { color: var(--eq-bad); }
.stat-card.acc .stat-num { color: #B45309; }
.module-row { display: grid; grid-template-columns: 200px 1fr 110px; gap: 12px; align-items: center; background: #fff; border: 1px solid var(--eq-border); border-radius: 12px; padding: 10px 16px; margin-bottom: 8px; }
.module-name { font-weight: 700; }
.module-score { text-align: right; color: var(--eq-muted); font-weight: 600; }
.message-card { background: var(--eq-accent-light); border-radius: 14px; padding: 14px 18px; margin-top: 14px; font-weight: 700; color: #92400E; }

/* ---------- About ---------- */
.about-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 14px; margin: 12px 0; }
.about-card { background: #fff; border: 1px solid var(--eq-border); border-radius: 16px; padding: 16px 18px; }
.about-card h4 { margin: 0 0 6px; }
.about-card p { margin: 0; color: var(--eq-muted); font-size: 14.5px; }
.tagline { text-align: center; font-size: 20px; font-weight: 800; color: var(--eq-primary-dark); margin-top: 18px; }

footer { display: none !important; }

@media (max-width: 700px) {
    .hero { padding: 24px 22px; }
    .hero h1 { font-size: 28px; }
    .q-text { font-size: 19px; }
    .module-row { grid-template-columns: 1fr; }
    .module-score { text-align: left; }
}
"""

# =====================================================
# APPLICATION
# =====================================================

total_words = sum(len(v) for v in vocabulary_data.values())
total_questions = (
    len(vocabulary_quiz)
    + len(grammar_quiz)
    + sum(len(d["questions"]) for d in reading_data.values())
    + sum(len(d["questions"]) for d in listening_data.values())
    + sum(len(d["questions"]) for d in challenge_data.values())
)

hero_html = f"""
<div class="hero">
  <h1>🎓 EnglishQuest</h1>
  <p>Explore English, improve your skills, and enjoy learning.</p>
  <p>Your English learning journey starts here.</p>
  <div class="hero-stats">
    <div class="hero-stat"><b>{total_words}</b><span>Vocabulary words</span></div>
    <div class="hero-stat"><b>{len(grammar_data)}</b><span>Grammar topics</span></div>
    <div class="hero-stat"><b>{len(reading_data)}</b><span>Reading texts</span></div>
    <div class="hero-stat"><b>{len(listening_data)}</b><span>Listening audio</span></div>
    <div class="hero-stat"><b>{total_questions}</b><span>Practice questions</span></div>
  </div>
</div>
"""

with gr.Blocks(
    title="EnglishQuest",
    theme=gr.themes.Soft(
        primary_hue="teal",
        secondary_hue="amber",
        neutral_hue="slate",
    ),
    css=custom_css,
) as demo:

    # Progress disimpan di browser pengguna (localStorage), jadi TIDAK hilang
    # saat halaman dimuat ulang atau server restart. Fallback ke State biasa
    # jika versi Gradio belum mendukung BrowserState.
    try:
        progress_state = gr.BrowserState(new_progress(), storage_key="englishquest_progress")
    except (AttributeError, TypeError):
        progress_state = gr.State(new_progress())

    gr.HTML(hero_html)

    with gr.Tabs() as tabs:

        # -------------------------------------------------
        # HOME
        # -------------------------------------------------
        with gr.Tab("🏠 Home", id="home"):
            gr.HTML(page_header("👋", "Welcome, English Learner!",
                                "Pick an activity below to start learning."))

            with gr.Row():
                btn_vocab = gr.Button("📖 Vocabulary Corner\nLearn new words by topic", elem_classes="feature-btn")
                btn_vquiz = gr.Button("📝 Vocabulary Quiz\nTest the words you know", elem_classes="feature-btn")
                btn_grammar = gr.Button("🧩 Grammar Zone\nStudy tenses & rules", elem_classes="feature-btn")
                btn_gquiz = gr.Button("✏️ Grammar Quiz\nPractice grammar questions", elem_classes="feature-btn")
            with gr.Row():
                btn_reading = gr.Button("📚 Reading Room\nRead by your level", elem_classes="feature-btn")
                btn_listening = gr.Button("🎧 Listening Lab\nListen and answer", elem_classes="feature-btn")
                btn_challenge = gr.Button("🏆 English Challenge\nEarn points & ranks", elem_classes="feature-btn")
                btn_progress = gr.Button("📊 My Progress\nSee your learning stats", elem_classes="feature-btn")

            gr.HTML("""
            <h3>🚀 How to learn with EnglishQuest</h3>
            <div class="step-grid">
              <div class="step-card"><div class="num">1</div><h4>Learn</h4><p>Study vocabulary and grammar in the Corner and Zone.</p></div>
              <div class="step-card"><div class="num">2</div><h4>Practice</h4><p>Read, listen, and answer questions at your own level.</p></div>
              <div class="step-card"><div class="num">3</div><h4>Challenge</h4><p>Collect points, build streaks, and reach Gold rank.</p></div>
              <div class="step-card"><div class="num">4</div><h4>Track</h4><p>Check My Progress to level up from Explorer to Master.</p></div>
            </div>
            """)

        # -------------------------------------------------
        # VOCABULARY CORNER
        # -------------------------------------------------
        with gr.Tab("📖 Vocabulary", id="vocab"):
            gr.HTML(page_header("📖", "Vocabulary Corner",
                                "Choose a category and explore English vocabulary."))
            with gr.Row():
                vocab_category = gr.Dropdown(
                    choices=list(vocabulary_data.keys()),
                    value="Animals",
                    label="Choose Vocabulary Category",
                    scale=3,
                )
                vocab_hide = gr.Checkbox(
                    label="🙈 Practice mode (hide meanings, hover to reveal)",
                    value=False,
                    scale=2,
                )
            vocab_display = gr.HTML(vocab_html("Animals"))

            vocab_category.change(vocab_html, [vocab_category, vocab_hide], vocab_display)
            vocab_hide.change(vocab_html, [vocab_category, vocab_hide], vocab_display)

        # -------------------------------------------------
        # VOCABULARY QUIZ
        # -------------------------------------------------
        with gr.Tab("📝 Vocab Quiz", id="vquiz"):
            gr.HTML(page_header("📝", "Vocabulary Quiz",
                                f"{len(vocabulary_quiz)} questions to test your vocabulary."))
            vq = build_quiz("Vocabulary Quiz", lambda: vocabulary_quiz, progress_state)

        # -------------------------------------------------
        # GRAMMAR ZONE
        # -------------------------------------------------
        with gr.Tab("🧩 Grammar", id="grammar"):
            gr.HTML(page_header("🧩", "Grammar Zone",
                                "Choose a topic to study English grammar."))
            grammar_topic = gr.Dropdown(
                choices=list(grammar_data.keys()),
                value="Simple Present Tense",
                label="Choose Grammar Topic",
            )
            grammar_display = gr.Markdown(grammar_data["Simple Present Tense"])
            grammar_topic.change(lambda t: grammar_data[t], grammar_topic, grammar_display)

        # -------------------------------------------------
        # GRAMMAR QUIZ
        # -------------------------------------------------
        with gr.Tab("✏️ Grammar Quiz", id="gquiz"):
            gr.HTML(page_header("✏️", "Grammar Quiz",
                                f"{len(grammar_quiz)} questions to practice your grammar."))
            gq = build_quiz("Grammar Quiz", lambda: grammar_quiz, progress_state)

        # -------------------------------------------------
        # READING ROOM
        # -------------------------------------------------
        with gr.Tab("📚 Reading", id="reading"):
            gr.HTML(page_header("📚", "Reading Room",
                                "Read the passage and answer the questions. Texts get longer and harder by level."))
            reading_title = gr.Dropdown(
                choices=list(reading_data.keys()),
                value="The School Garden",
                label="Choose Reading Material (Beginner → Advanced)",
            )
            with gr.Row(equal_height=False):
                with gr.Column(scale=1):
                    reading_display = gr.HTML(reading_html("The School Garden"))
                    with gr.Accordion("🔤 Word Helper (difficult words)", open=False):
                        reading_glossary = gr.Markdown(glossary_md("The School Garden"))
                with gr.Column(scale=1):
                    rq = build_quiz(
                        "Reading Room",
                        lambda t: reading_data[t]["questions"],
                        progress_state,
                        selector=reading_title,
                        shuffle_questions=False,
                    )

            reading_title.change(
                fn=lambda t: (reading_html(t), glossary_md(t)) + rq["start"](t),
                inputs=reading_title,
                outputs=[reading_display, reading_glossary] + rq["outputs"],
            )

        # -------------------------------------------------
        # LISTENING LAB
        # -------------------------------------------------
        with gr.Tab("🎧 Listening", id="listening"):
            gr.HTML(page_header("🎧", "Listening Lab",
                                "Improve your listening skills through short passages."))
            gr.Markdown("""
**How to use:** 1) Choose a material. 2) Press **Play Audio**. 3) Listen carefully (replay as many times as you like). 4) Answer the questions. 5) Check your score.
""")
            listening_title = gr.Dropdown(
                choices=list(listening_data.keys()),
                value="A Day at School",
                label="Choose Listening Material",
            )
            listening_level = gr.HTML(listening_level_html("A Day at School"))

            gr.HTML("""
            <div class="audio-card">
              <div class="audio-icon">🎧</div>
              <div>
                <h3>Listening Audio</h3>
                <p>Press <b>Play Audio</b> and listen carefully. The audio uses your browser's English voice
                (works best in Chrome, Edge, or Safari). Make sure your volume is on.</p>
              </div>
            </div>
            """)
            with gr.Row():
                play_btn = gr.Button("▶️ Play Audio", variant="primary", scale=3)
                pause_btn = gr.Button("⏸️ Pause", scale=2)
                resume_btn = gr.Button("⏯️ Resume", scale=2)
                stop_btn = gr.Button("⏹️ Stop", scale=2)
            speed = gr.Slider(
                minimum=0.6, maximum=1.2, value=0.85, step=0.05,
                label="🐢 Speed (slow → fast)",
            )
            with gr.Accordion("📜 Transcript (try listening first, then check!)", open=False):
                listening_script = gr.Markdown(listening_data["A Day at School"]["script"])

            play_btn.click(fn=None, inputs=[listening_title, speed], outputs=None, js=JS_PLAY)
            pause_btn.click(fn=None, inputs=None, outputs=None, js=JS_PAUSE)
            resume_btn.click(fn=None, inputs=None, outputs=None, js=JS_RESUME)
            stop_btn.click(fn=None, inputs=None, outputs=None, js=JS_STOP)

            gr.HTML("<h3>📝 Comprehension Questions</h3>")
            lq = build_quiz(
                "Listening Lab",
                lambda t: listening_data[t]["questions"],
                progress_state,
                selector=listening_title,
                shuffle_questions=False,
            )

            listening_title.change(
                fn=lambda t: (listening_level_html(t), listening_data[t]["script"]) + lq["start"](t),
                inputs=listening_title,
                outputs=[listening_level, listening_script] + lq["outputs"],
            ).then(fn=None, inputs=None, outputs=None, js=JS_STOP)

        # -------------------------------------------------
        # ENGLISH CHALLENGE
        # -------------------------------------------------
        with gr.Tab("🏆 Challenge", id="challenge"):
            gr.HTML(page_header("🏆", "English Challenge",
                                "Answer correctly, build a streak, and earn your rank!"))
            challenge_category = gr.Dropdown(
                choices=list(challenge_data.keys()),
                value="Vocabulary Challenge",
                label="Choose Your Challenge",
            )
            challenge_info = gr.HTML(challenge_info_html("Vocabulary Challenge"))
            cq = build_quiz(
                lambda c: c,
                lambda c: challenge_data[c]["questions"],
                progress_state,
                selector=challenge_category,
                challenge=True,
            )

            challenge_category.change(
                fn=lambda c: (challenge_info_html(c),) + cq["start"](c),
                inputs=challenge_category,
                outputs=[challenge_info] + cq["outputs"],
            )

        # -------------------------------------------------
        # MY PROGRESS
        # -------------------------------------------------
        with gr.Tab("📊 My Progress", id="progress") as progress_tab:
            gr.HTML(page_header("📊", "My Progress",
                                "Your personal learning dashboard."))
            progress_display = gr.HTML(progress_report(new_progress()))
            with gr.Row():
                refresh_progress = gr.Button("🔄 Refresh My Progress", variant="primary")
                reset_progress = gr.Button("🗑️ Reset Progress")
            gr.Markdown(
                "**Note:** Your progress is saved in this browser on this device, so it is still "
                "here when you come back. Use another browser or device and you will start fresh. "
                "Press **Reset Progress** to start over."
            )

            refresh_progress.click(progress_report, progress_state, progress_display)
            progress_tab.select(progress_report, progress_state, progress_display)

            def reset_all_progress():
                fresh = new_progress()
                return fresh, progress_report(fresh)

            reset_progress.click(reset_all_progress, None, [progress_state, progress_display])

        # -------------------------------------------------
        # ABOUT
        # -------------------------------------------------
        with gr.Tab("ℹ️ About", id="about"):
            gr.HTML(page_header("ℹ️", "About EnglishQuest",
                                "An interactive English learning application for junior and senior high school students."))
            gr.HTML("""
            <div class="about-grid">
              <div class="about-card"><h4>📖 Vocabulary Corner</h4><p>70 words in 5 categories with examples and a practice mode.</p></div>
              <div class="about-card"><h4>📝 Vocabulary Quiz</h4><p>20 shuffled questions with instant feedback.</p></div>
              <div class="about-card"><h4>🧩 Grammar Zone</h4><p>7 topics with formulas, rules, tables, and common mistakes.</p></div>
              <div class="about-card"><h4>✏️ Grammar Quiz</h4><p>10 questions covering the topics in Grammar Zone.</p></div>
              <div class="about-card"><h4>📚 Reading Room</h4><p>Beginner, Intermediate, and Advanced texts with a word helper.</p></div>
              <div class="about-card"><h4>🎧 Listening Lab</h4><p>Audio with speed control and a hidden transcript.</p></div>
              <div class="about-card"><h4>🏆 English Challenge</h4><p>4 challenges with points, streak bonus, and ranks.</p></div>
              <div class="about-card"><h4>📊 My Progress</h4><p>Accuracy, XP, level, and results per activity.</p></div>
            </div>
            <div class="tagline">Learn English. Explore More. Grow Every Day!</div>
            """)

    # -------------------------------------------------
    # Navigasi tombol di Home
    # -------------------------------------------------
    for button, tab_id in [
        (btn_vocab, "vocab"), (btn_vquiz, "vquiz"), (btn_grammar, "grammar"),
        (btn_gquiz, "gquiz"), (btn_reading, "reading"), (btn_listening, "listening"),
        (btn_challenge, "challenge"), (btn_progress, "progress"),
    ]:
        button.click(
            fn=lambda t=tab_id: gr.update(selected=t),
            inputs=None,
            outputs=tabs,
        )

    # -------------------------------------------------
    # Inisialisasi setiap kuis saat halaman dibuka
    # -------------------------------------------------
    demo.load(fn=vq["start"], inputs=None, outputs=vq["outputs"])
    demo.load(fn=gq["start"], inputs=None, outputs=gq["outputs"])
    demo.load(fn=lambda: rq["start"]("The School Garden"), inputs=None, outputs=rq["outputs"])
    demo.load(fn=lambda: lq["start"]("A Day at School"), inputs=None, outputs=lq["outputs"])
    demo.load(fn=lambda: cq["start"]("Vocabulary Challenge"), inputs=None, outputs=cq["outputs"])
    # Tampilkan progress tersimpan saat halaman dibuka
    demo.load(fn=progress_report, inputs=progress_state, outputs=progress_display)


# =====================================================
# LAUNCH APPLICATION
# =====================================================

if __name__ == "__main__":
    # Lokal (VS Code): otomatis http://127.0.0.1:7860
    # Hosting (Render, Railway, dll. yang mengatur variabel PORT): pakai 0.0.0.0
    # Hugging Face Spaces diatur otomatis oleh Gradio.
    if os.environ.get("PORT"):
        demo.queue().launch(
            server_name="0.0.0.0",
            server_port=int(os.environ["PORT"]),
        )
    else:
        demo.queue().launch()
