# 🧠 AI Code Bug Explanation Assistant

An AI-powered web application that analyzes programming code, detects bugs, and provides clear explanations along with corrected code.  
Built using **Streamlit** and a **free Hugging Face transformer model**, with **no API key required**.

---

## ✨ Features

- 🔍 Detects syntax or logical errors in code
- 🧠 Explains why the error occurs in a simple manner
- ✅ Provides corrected code in a **copy-ready format**
- 📖 Explains what was fixed and why it works
- 🌐 Fully deployable on **Streamlit Cloud**
- 💸 Completely **free** (no paid APIs)
- 🧑‍🎓 Beginner-friendly and ideal for academic projects

---

## 🛠 Supported Programming Languages

- Python  
- C  
- C++  
- Java  
- JavaScript  

---

## 🧰 Technologies Used

- **Python**
- **Streamlit** – for the web interface
- **Hugging Face Transformers**
- **FLAN-T5 Small** (Sequence-to-Sequence Transformer Model)
- **PyTorch**

---

## 🧠 How the System Works

1. User selects a programming language
2. User enters code (and optional error message)
3. The AI model analyzes the code
4. The system displays:
   - Error type
   - Reason for the error
   - Corrected code (minimal changes)
   - Explanation of the fix

To ensure consistent output, the application applies **post-processing** so that explanations and copy-ready code are always shown, even if the model response varies.

---

## 🚀 Installation & Local Execution

### 1️⃣ Clone the Repository
git clone https://github.com/your-username/ai_code_bug_assistant.git
cd ai_code_bug_assistant

## Hindsight Integration
Stores previous debugging sessions using Hindsight Retain and retrieves similar bugs using Recall.
