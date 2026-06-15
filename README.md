# AI Chatbot

## Project Overview

AI Chatbot is a rule-based conversational assistant developed using Python and Streamlit. The chatbot is designed to recognize predefined user intents and provide relevant responses through a simple and interactive web interface.

This project was developed as part of the Week 2 Artificial Intelligence Internship Assignment.

---

## Features

* Supports 10+ predefined intents
* Natural language keyword matching
* Multi-turn conversation support
* Session-based chat history
* Fallback response for unknown queries
* User-friendly Streamlit interface
* Easy to customize and extend

---

## Technologies Used

* Python 3.x
* Streamlit
* JSON

---

## Project Structure

```text
AI-Chatbot/
│
├── app.py
├── intents.json
├── README.md
└── screenshots/
```

---

## Supported Intents

| Intent   | Example Input     |
| -------- | ----------------- |
| Greeting | hi, hello         |
| Name     | what is your name |
| Help     | help, support     |
| Thanks   | thank you         |
| Goodbye  | bye, goodbye      |
| Weather  | weather           |
| Time     | current time      |
| Project  | assignment        |
| Creator  | who made you      |
| Course   | course details    |
| Age      | how old are you   |
| Location | where are you     |
| Joke     | tell me a joke    |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Chatbot.git
cd AI-Chatbot
```

### Install Dependencies

```bash
pip install streamlit
```

---

## Running the Project

Run the application using:

```bash
python -m streamlit run app.py
```

The chatbot will open automatically in your web browser.

---

## Sample Conversation

```text
User: hi
Bot: Hello! How can I help you?

User: what is your name
Bot: My name is YogiBot. I am your AI assistant.

User: tell me a joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs!
```

---

## Fallback Handling

If the chatbot cannot recognize a user query, it responds with:

```text
Sorry, I don't understand that.
```

This ensures graceful handling of unsupported inputs.

---

## Screenshots

Screenshots demonstrating:

* Greeting interaction
* Intent recognition
* Fallback response
* Multi-turn conversation

are available in the screenshots folder.

---

## Future Improvements

* Machine Learning based intent classification
* NLP preprocessing with NLTK or spaCy
* Voice input support
* Database integration
* Integration with OpenAI/Gemini APIs

---

## Author

Yogesh Negi

Artificial Intelligence Internship – Week 2

WeIntern Pvt Ltd
