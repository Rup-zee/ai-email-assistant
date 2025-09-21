# AI-Powered Email Summarization & Deadline Tracking Assistant

A Python project that automatically:
- Fetches unread emails from Gmail (IMAP)
- Cleans and preprocesses email text
- Summarizes emails using OpenAI GPT or a local Hugging Face model
- Extracts deadlines, meeting dates, and action items
- Saves results to CSV for easy tracking
- (Optional) Displays results on a simple Flask dashboard

## 🚀 Features
- Automated email fetching (IMAP)
- Smart summarization (GPT-powered or local model)
- Deadline detection with NLP
- Structured CSV export
- Simple web dashboard (Flask)

## 🛠 Tech Stack
Python, IMAP, BeautifulSoup, dateparser, OpenAI/HuggingFace, Pandas, Flask

## 📦 Installation
```bash
git clone https://github.com/YOUR_USERNAME/ai-email-assistant.git
cd ai-email-assistant
python -m venv venv
source venv/bin/activate   # On Windows use venv\Scripts\activate
pip install -r requirements.txt
```

## 🔑 Environment Setup
Create a `.env` file:
```
IMAP_HOST=imap.gmail.com
EMAIL_ADDRESS=your.email@gmail.com
EMAIL_PASSWORD=your_app_password_here
OPENAI_API_KEY=sk-...
HF_API_KEY=hf_...
```

## ▶️ Usage
```bash
python main.py
```

Optional dashboard:
```bash
python app.py
```

## 📄 License
MIT License (see LICENSE file)
