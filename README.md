# Banking Customer Support Chatbot (LangChain)

This project is an AI-powered chatbot for banking customer support, built using Python, Streamlit, LangChain, and OpenAI. The chatbot can answer customer queries and provide account information using a conversational interface.

## Setup Instructions

### 1. Clone or Download the Project
Place the files in your desired directory, e.g.:
```
C:\Users\Pramila J\Documents\InsuranceProject
```


### 2. Install Required Python Packages
Open PowerShell or Command Prompt and run:
```
python -m pip install streamlit pandas langchain openai langchain_community
```

### 3. Set Up OpenAI API Key
You need an OpenAI API key to use the chatbot. You can set it directly in the code (already done in `banking_chatbot.py`).

> **Note:** Free OpenAI API usage is limited to initial trial credits. After that, you must add billing information.

### 4. Commands to Execute in Terminal
Below are the commands you need to run for setup and execution:

1. **Install dependencies:**
	```
	python -m pip install streamlit pandas langchain openai langchain_community
	```
2. **Navigate to your project folder:**
	```
	cd "C:\Users\Pramila J\Documents\InsuranceProject"
	```
3. **Run the Streamlit chatbot app:**
	```
	streamlit run banking_chatbot.py
	```

Follow these steps in order to set up and launch your chatbot.

### 5. Interact with the Chatbot
- The app will open in your browser.
- Enter your banking queries in the chatbox and get responses.

## Troubleshooting
- If you see `ModuleNotFoundError`, install missing packages as shown above.
- If you see `RateLimitError` or `insufficient_quota`, your OpenAI account has run out of free credits.
- For unlimited free usage, consider switching to a local or open-source LLM (not covered in this README).

## Project Files
- `banking_chatbot.py`: Main chatbot code
- `README.md`: This file

## Credits
- Built with [Streamlit](https://streamlit.io/), [LangChain](https://langchain.com/), and [OpenAI](https://openai.com/)

---
For further help, contact your instructor or refer to the official documentation for each library.