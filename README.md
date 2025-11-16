# AI Assistant Personal - Chat Application

A full-stack chat application featuring a React frontend and Flask backend proxy to interact with an AI assistant powered by n8n workflows.

---

## 📁 Project Structure

```
AI Assistant Personal/
├── chat-frontend/          # React + Vite frontend
│   ├── src/
│   │   ├── App.jsx        # Main portfolio + chat toggle
│   │   ├── Chatbot.jsx    # Chat UI component
│   │   ├── main.jsx       # React entry point
│   │   └── App.css        # Styles
│   ├── package.json
│   └── README.md          # Frontend documentation
├── chat-backend/           # Flask API proxy
│   ├── app.py             # Flask server
│   ├── requirements.txt   # Python dependencies
│   └── README.md          # Backend documentation
└── README.md              # This file
```

---

## 🚀 Quick Start

### Prerequisites
- **Node.js** (v16+) and npm
- **Python** (3.8+)
- **n8n webhook** URL (or configure your own AI service)

### 1. Clone the Repository
```bash
cd "c:\Users\karth\OneDrive\Desktop\AI Assistant Personal"
```

### 2. Start the Backend
```bash
cd chat-backend
python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```
Backend runs on **http://localhost:8000**

### 3. Start the Frontend
```bash
cd ../chat-frontend
npm install
npm run dev
```
Frontend runs on **http://localhost:5173**

---

## 🛠️ Features

### Frontend
- React 19 + Vite
- Portfolio hero section with profile photo
- Fixed chatbot UI on the right side
- Real-time typing indicator
- Responsive design

### Backend
- Flask REST API
- CORS-enabled proxy to n8n webhook
- Session management
- Error handling

---

## 📖 Documentation

- **Frontend Guide**: See [`chat-frontend/README.md`](./chat-frontend/README.md)
- **Backend Guide**: See [`chat-backend/README.md`](./chat-backend/README.md)

---

## 🔧 Configuration

### Backend Environment Variables
Create a `.env` file in `chat-backend/`:
```env
N8N_WEBHOOK=https://your-n8n-instance.com/webhook/your-id
PORT=8000
```

### Frontend API Endpoint
Update the fetch URL in `chat-frontend/src/Chatbot.jsx` if backend runs on a different port:
```javascript
const response = await fetch("http://localhost:8000/api/chat", {
```

---

## 📝 Scripts

### Frontend
```bash
npm run dev      # Start dev server
npm run build    # Build for production
npm run preview  # Preview production build
npm run lint     # Run ESLint
```

### Backend
```bash
python app.py    # Start Flask server
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is for personal use.

---

## 👤 Author

**Karthik**  
AI Assistant Personal Portfolio & Chat Application

---

## 🐛 Troubleshooting

### Frontend won't connect to backend
- Ensure backend is running on port 8000
- Check CORS configuration in `app.py`
- Verify fetch URL in `Chatbot.jsx`

### Backend can't reach n8n
- Confirm `N8N_WEBHOOK` environment variable is set
- Test webhook URL directly with curl/Postman
- Check n8n workflow is active

### Build errors
```bash
# Frontend
rm -rf node_modules package-lock.json
npm install

# Backend
pip install --upgrade -r requirements.txt
```