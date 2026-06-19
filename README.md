# AI Chatbot for College Helpdesk

This is an AI-powered chatbot designed to answer student queries regarding admissions, exams, and campus facilities. It uses Rule-Based Intent Classification combined with a Real-Time API fallback for general questions.

## Features
* **Machine Learning Intent Classification:** Uses Scikit-learn and NLTK to understand student queries based on training data.
* **Real-time Fallback:** Automatically fetches real-time answers (time, date, general info) using DuckDuckGo search if the bot doesn't know the answer.
* **Modern UI:** Clean, responsive web interface built with HTML, CSS, and jQuery.
* **Python Flask Backend:** A lightweight and fast server infrastructure.

---

## How to Run the Project (Step-by-Step)

Follow these simple steps to run your project on any computer:

### Step 1: Open the Terminal
Open your IDE (like VS Code or Cursor) and open the terminal at this project folder path:
`Desktop\Internship\Artificial Intelligence\AI Chatbot for College Helpdesk`

### Step 2: Install Required Libraries
Before running the code, you need to install all the required Python libraries. Run this exact command in the terminal:
```bash
pip install -r requirements.txt
```
*(Wait a minute for the installation to finish).*

### Step 3: Run the Flask Server
Once the installation is complete, you can start the application by running the main Python file:
```bash
python app.py
```

### Step 4: Open in your Browser
When the server starts successfully, it will display a message like `* Running on http://127.0.0.1:5000`. 
Hold the **Ctrl** key on your keyboard and **Click** on that link in the terminal, OR open Google Chrome and type:
**http://127.0.0.1:5000**

---

## How it works (For your Internship / College Viva)
If your professor or mentor asks how the project works, you can explain:
1. **NLTK & Tokenization:** The bot first breaks down the user's sentence into individual words (tokens).
2. **TF-IDF Vectorization:** It converts the text into mathematical vectors so the Machine Learning model can understand the frequency of important keywords.
3. **Linear SVC (Support Vector Machine):** The model classifies the student's question into predefined "intents" (like greeting, admission, fees, etc.) based on `intents.json`.
4. **Real-time Fallback:** If the confidence of the ML prediction is too low, the code automatically intercepts it. If they asked about time/date, it uses the native Python system. Otherwise, it scrapes DuckDuckGo using `duckduckgo-search` to fetch real-world data instantly!
