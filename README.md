# AI-Powered Learning Path Generator

A Streamlit app that generates a personalized, day-wise learning plan
using Google Gemini AI. Built for the MCP Mega Workshop submission.

## How to run (do this on YOUR laptop, not here)

### 1. Get a free Gemini API key
- Go to https://aistudio.google.com/
- Log in with Google
- Click "Get API key" → "Create API Key"
- Copy the key

### 2. Unzip this project folder
Extract `learning-path-generator.zip` anywhere on your laptop.

### 3. Open a terminal inside the folder
```bash
cd learning-path-generator
```

### 4. Create a virtual environment
```bash
python -m venv venv
```

Activate it:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

### 5. Install requirements
```bash
pip install -r requirements.txt
```

### 6. Add your Gemini API key
Open `config.py` and paste your key:
```python
GEMINI_API_KEY = "your_key_here"
```
(Or skip this — you can also paste it directly in the app's sidebar.)

### 7. Run the app
```bash
streamlit run app.py
```

It will open automatically at http://localhost:8501

### 8. Use it
- Enter your Gemini API key in the sidebar (if not already in config.py)
- Type a goal, e.g. "I want to learn Python basics in 5 days"
- Click "Generate Learning Path"

## Screenshots to take for submission
1. VS Code showing the project files
2. Streamlit UI with your goal typed in (before generating)
3. Streamlit UI showing the generated learning path (after generating)

Upload these 3 screenshots to Cloudinary, copy the links, and paste them
into the MCP Mega Workshop submission form under "Learning Path Generator".
