# Chat - AI Chatbot

A Flask-based chatbot powered by Groq (LLaMA 3.1).

## Setup

### 1. Clone the repository
```bash
git clone <repo-url>
cd chatbot-cohere
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the project root:
```
export GROQ_API_KEY="your_groq_api_key_here"
```

Get your API key from https://console.groq.com/keys

### 5. Load environment variables and run
```bash
source .env                    # Linux/Mac
set GROQ_API_KEY=your_key      # Windows CMD
python app.py
```

The app will be running at **http://127.0.0.1:5000**
