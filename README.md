# 🍽️ AI Restaurant & Menu Generator

🚀 **[Try the Live App Here](https://restaurant-app-shark.streamlit.app/)**

An interactive AI web application built with **LangChain** and **Streamlit** that generates a unique restaurant name and a curated emoji menu for any cuisine.

## ✨ Features
* **Custom & Quick-Select Cuisines:** Type any cuisine (e.g., *Indian, Italian, Korean, Lebanese*) or pick from popular presets in the sidebar.
* **Sequential AI Chaining:** Uses LangChain Expression Language (LCEL) to first invent a restaurant name and then pass that name to a second chain to generate 8 signature dishes with emojis and descriptions.
* **Fast & Free Inference:** Powered by the **Groq API** (`openai/gpt-oss-120b`).

---

## 🛠️ Tech Stack
* **Python 3.10+**
* **LangChain (`langchain-core`, `langchain-groq`)**
* **Streamlit**
* **Groq Cloud API**

---

## 🚀 Setup & Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/harsh-sankhe/Restaurant-App.git
cd Restaurant-App
```

### 2. Create & Activate a Virtual Environment
* **Mac / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```
* **Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Your Free Groq API Key
1. Get a free API key from [Groq Console](https://groq.com).
2. Create a `.env` file in the root folder and add your key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

### 5. Run the App
```bash
streamlit run main.py
```
The app will open automatically in your browser at `http://localhost:8501`.

---

## 📁 Project Structure
* `main.py` – Streamlit frontend UI
* `langchain_helper.py` – LangChain LCEL sequential pipeline & Groq integration
* `requirements.txt` – Python dependencies
* `.gitignore` – Excludes `.env` and `venv/` from version control
