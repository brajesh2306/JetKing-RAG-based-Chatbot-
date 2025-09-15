🚀 JetKing RAG-based Chatbot

A Retrieval-Augmented Generation (RAG) Chatbot built with FastAPI (backend), Gemini API (LLM), and a lightweight HTML/CSS/JS frontend.
Supports text + voice input/output, chat history management, and a ChatGPT-style UI.

⚡ Features

✅ RAG-powered answers using Gemini API

✅ Text + Voice chat support (Speech-to-Text + Text-to-Speech)

✅ Chat history & auto-title generation for sessions

✅ New Chat option (start fresh conversation anytime)

✅ Send button disabled while bot is replying

✅ Responsive design (works on desktop & mobile)

🛠️ Installation
1️⃣ Clone the Repository
git clone https://github.com/brajesh2306/JetKing-RAG-based-Chatbot-
cd JetKing-RAG-based-Chatbot

2️⃣ Create Virtual Environment & Install Dependencies
python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)

pip install -r requirements.txt

3️⃣ Set Environment Variables

Create a .env file in the app/ folder:

GEMINI_API_KEY=your_gemini_api_key_here

4️⃣ Run Backend Server
cd app
uvicorn main:app --reload 

5️⃣ Run Frontend

Simply open frontend/index.html in your browser. 🎉

🎤 Voice Features

Click 🎤 Mic button → Speak your query → Bot replies in text + speech

If you type manually, bot replies in text only

📸 Screenshots

(Add some screenshots here once UI is ready)

🔮 Roadmap

 Export/Download chat history as PDF/JSON

 Dark/Light theme toggle

 Multi-language voice support

 User authentication

🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

📜 License

MIT License © 2025 
