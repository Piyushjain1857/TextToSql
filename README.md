# 🗄️ Text to SQL with Gemini

Convert natural language questions into SQL queries using Google's Gemini AI and retrieve data from a SQLite database through an interactive Streamlit application.

## 🚀 Overview

This project allows users to query a database without writing SQL manually. Simply enter a question in plain English, and Gemini generates the corresponding SQL query behind the scenes, executes it on a SQLite database, and displays the results.

Example:

**Input**

```
Show all students in Data Science class
```

**Output**

| NAME | CLASS | SECTION | MARKS |
|------|---------|---------|--------|
| Rahul | Data Science | A | 92 |
| Priya | Data Science | B | 88 |

---

## ✨ Features

- 🤖 Natural Language to SQL using Gemini AI
- 🗄️ SQLite database integration
- 📊 Displays query results in a clean table
- ⚡ Fast and lightweight Streamlit interface
- 🔒 API key managed using `.env`
- 🧹 Clean and modular Python code
- ❌ SQL generation remains hidden from users

---

## 🛠️ Tech Stack

- Python 3.10+
- Streamlit
- Google Gemini API
- SQLite
- python-dotenv

---

## 📂 Project Structure

```
TextToSql/
│
├── app.py                 # Main Streamlit application
├── student.db             # SQLite database
├── .env                   # Gemini API Key
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/TextToSql.git

cd TextToSql
```

### 2. Create a Virtual Environment

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

You can obtain an API key from:

https://aistudio.google.com/app/apikey

---

### 5. Run the Application

```bash
streamlit run app.py
```

The application will start at

```
http://localhost:8501
```

---

## 💬 Example Questions

- Show all students.
- Show student names only.
- List students with marks greater than 80.
- Count the total number of students.
- Show students from Data Science class.
- Display students in Section A.
- Who scored the highest marks?
- Show students with marks between 70 and 90.

---

## 🧠 How It Works

1. User enters a question in plain English.
2. Gemini AI converts the question into an SQL query.
3. The application executes the SQL query on the SQLite database.
4. Results are fetched.
5. Streamlit displays the data in a table.

```
User Question
      │
      ▼
 Gemini AI
      │
      ▼
 SQL Query
      │
      ▼
 SQLite Database
      │
      ▼
 Query Result
      │
      ▼
 Streamlit UI
```

---

## 📦 Requirements

```
streamlit
google-generativeai
python-dotenv
```

or install directly

```bash
pip install streamlit google-generativeai python-dotenv
```

---

## 🔒 Environment Variables

| Variable | Description |
|----------|-------------|
| GOOGLE_API_KEY | Google Gemini API Key |

---

## 📸 Application Preview

The application contains:

- Clean Streamlit UI
- Natural language input
- AI-powered SQL generation (hidden)
- Result table
- Error handling

---

## 🚧 Future Improvements

- Support multiple database tables
- PostgreSQL/MySQL support
- Query history
- Export results to CSV
- Database schema upload
- Authentication
- SQL validation
- Dark mode UI
- Chat interface
- Voice input

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Add new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Piyush Jain**

If you found this project useful, consider giving it a ⭐ on GitHub.