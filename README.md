# Groq CLI Assistant

A simple but fully functional command-line assistant that sends user questions to a Groq Llama 3.1 model and streams back the AI's reply.  
Built for learning **LLM APIs**, **prompting**, and **Python CLI interaction loops** as part of an AI engineering upskilling sprint.

---

## 🔧 Features

- Interactive CLI loop (multi-turn conversation)
- Integrates with **Groq's ultra-fast Llama 3.1 models**
- Basic error handling (network issues, empty input, exceptions)
- Clean project structure (`src/` with isolated script)
- Easy to extend into more advanced tools or automations

---

## 📁 Project Structure

groq-cli-assistant/
│
├── src/
│ └── cli.py # main Python script
│
├── .gitignore
├── README.md
├── requirements.txt
---

_____________________________________________________________________________________________________________________

## ▶️ How to Run Locally

1. **Clone the repository**

```bash
git clone https://github.com/LaminaSA/groq-cli-assistant.git
cd groq-cli-assistant

### 2. **Create and activate a virtual environment** 

python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux

### 3. **Install Dependencies**

pip install -r requirements.txt

### 4. **Add your API key**

Open src/cli.py and replace:
client = Groq(api_key="YOUR_API_KEY_HERE")
with your key

### 5. *Run the assistant*
python src/cli.py

_____________________________________________________________________________________________________________________

💬 Example interaction
Groq CLI Assistant
Type 'q', 'quit', or 'exit' to end the session.

Ask the AI something: how do I make a curry using mango chutney?
AI reply:

You can make a delicious mango chutney curry by...
_____________________________________________________________________________________________________________________

How It Works
Takes user input via Python's input()
Sends it as a message to Groq.chat.completions.create()
Reads the model’s response
Prints formatted output back to the user
Loops until the user quits

_____________________________________________________________________________________________________________________

🚀 Future Improvements (Planned)
Add streaming responses
Add logging and timestamps
Build a simple Tkinter or TUI interface
Allow model selection (llama-3.1-70b, mixtral-8x7b, etc.)
Add memory (conversation history)
Create a packaged install (pip install groq-cli-assistant)

_____________________________________________________________________________________________________________________

📚 Learning Goals & Outcomes
This project was built to learn and demonstrate:
Calling LLM APIs from Python
Handling model responses safely
Structuring a real-world project folder
Writing maintainable CLI tools
Following GitHub best practices (README, .gitignore, version control)



