# M6P4 Guide — Struktur Database (Quiz Project)

## 🎯 Tujuan
Memahami cara merancang database untuk aplikasi quiz yang akan dipakai sampai M6P8.

---

## 🧠 Konsep Inti

### 1. Entity (Tabel)
- `quiz` → daftar quiz
- `question` → daftar soal
- `quiz_content` → penghubung quiz & soal

### 2. Relasi
- Many-to-Many:
  - 1 quiz → banyak soal
  - 1 soal → bisa ada di banyak quiz

➡️ Solusi: pakai tabel penghubung (`quiz_content`)

---

## 🏗️ Struktur Database

```
quiz (id, name)
question (id, question, answer, wrong1, wrong2, wrong3)
quiz_content (id, quiz_id, question_id)
```

---

## 🔑 Konsep Penting

### Primary Key
- Identifier unik tiap data
- Contoh: `id`

### Foreign Key
- Menghubungkan antar tabel
- `quiz_id` → ke `quiz.id`
- `question_id` → ke `question.id`

---

## 💻 Perintah SQL Penting

- CREATE TABLE → bikin tabel
- INSERT → tambah data
- SELECT → ambil data
- DROP → hapus tabel

---

## 🔍 Query Relasi (Core Logic)

Mengambil soal berdasarkan quiz:

```sql
SELECT qc.id, q.question, q.answer
FROM quiz_content qc
JOIN question q ON qc.question_id = q.id
WHERE qc.quiz_id = ?
```

---

## 🧱 Struktur Project (Recommended)

```
quiz_project/
├── db/
│   ├── connection.py
│   └── schema.py
├── scripts/
│   └── seed.py
├── main.py
└── quiz.sqlite
```

---

## 🧠 Cara Berpikir

1. Mulai dari kebutuhan (quiz app)
2. Tentukan entity (quiz, question)
3. Tentukan relasi (many-to-many)
4. Implementasi dengan tabel penghubung

---

## ⚠️ Common Mistakes

- ❌ Gabung semua data dalam 1 tabel
- ❌ Tidak pakai foreign key
- ❌ Hardcode data tanpa struktur

---

## 🚀 Output yang Harus Bisa

- Membuat tabel dengan relasi
- Mengisi data ke database
- Mengambil data dari beberapa tabel

---

## 🔥 Next (M6P5)

Database ini akan dipakai untuk:
- Menampilkan quiz di web
- Mengambil soal satu per satu
- Menyimpan progress user

👉 Jadi pastikan struktur database sudah benar.

