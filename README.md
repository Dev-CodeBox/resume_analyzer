# AI Resume Analyzer (Django + Tailwind)

A Django web app that analyzes PDF resumes and provides an AI-generated job-fit score, personalized feedback, and suggested career roles using Groq.

---

## ✨ Features

- Upload PDF resumes for analysis
- AI-generated **Job-Fit Score**
- Personalized **Feedback** with improvement tips
- Suggested **Career Roles** based on skills and experience
- Beautiful, responsive UI built with Tailwind CSS
- Dark and light mode support
- Secure CSRF-protected Django form handling

---

## How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/Dev-CodeBox/resume_analyzer.git
cd resume_analyzer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Environment Variables

Create a `.env` file and add your Groq API key:

```
GROQ_API_KEY=your_key_here
```

### 4. Run Tailwind

```bash
python manage.py tailwind start
```

### 5. Start the Django Server

```bash
python manage.py runserver
```

Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Example Usage

- **Upload**: `resume.pdf`
- **Output**:
  - Score: 90 / 100
  - Feedback:
    - "Add more measurable achievements."
    - "Optimize skills section for clarity."
  - Suggested Roles:
    - Software Developer
    - Backend Engineer
    - Full Stack Developer

---

## Technologies Used

- Python & Django
- Tailwind CSS
- Groq API (AI analysis engine)
- Django Templates (Jinja)
- Vanilla JavaScript (progress bar and UI interactions)

---

## Preview

### Home Page

![Home Page](./assets/home.png)

### Upload Resume Page

![Upload Page](./assets/upload.png)

### Analysis Results

![Result Page](./assets/result.png)

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
