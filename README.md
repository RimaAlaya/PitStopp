# 🚗 PitStop - Multilingual Automotive AI Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange.svg)](https://openai.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## 📖 Overview

**PitStop** is an intelligent automotive AI assistant designed to help drivers diagnose car problems such as unusual noises, vibrations, and Diagnostic Trouble Codes (DTCs). Developed as part of the **WayCare** solution at XELERO, PitStop leverages OpenAI's GPT-4o-mini to provide conversational, multilingual support through both a CLI interface and a REST API via FastAPI.

### 🎥 Demo Video

[![PitStop Demo](https://img.youtube.com/vi/mAik-ViM5YQ/maxresdefault.jpg)](https://youtu.be/mAik-ViM5YQ)

*Click the image above to watch the full demo*q

### 🎯 Key Features

- **🌍 Multilingual Support**: Automatic language detection (English, French, Arabic) with seamless responses
- **🔊 Noise & Vibration Diagnosis**: Analyzes descriptions (e.g., "grinding sound") and suggests possible causes with severity levels (🟢🟠🔴)
- **🔧 DTC Code Explanation**: Decodes trouble codes (e.g., P0420) with symptoms, consequences, and troubleshooting steps
- **💬 Conversational Interface**: Terminal-based CLI for quick testing and prototyping
- **🚀 REST API**: FastAPI endpoints for seamless integration into external applications
- **🎨 Modern Web UI**: Beautiful, responsive chat interface with real-time streaming responses
- **🔒 Secure**: API key authentication and Basic Auth protection for sensitive endpoints
- **🐳 Docker Ready**: Fully containerized with Docker and Docker Compose support

---

## 🏗️ Architecture

```
PitStop/
├── html/
│   └── index.html          # Web chat interface
├── .venv/                  # Virtual environment (not tracked)
├── .env                    # Environment variables (not tracked)
├── .env.example            # Template for environment variables
├── .env.local              # Local overrides (not tracked)
├── docker-compose.yml      # Docker Compose configuration
├── Dockerfile              # Docker image definition
├── main.py                 # Main application logic
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── .gitignore              # Git ignore rules
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Docker & Docker Compose (optional, for containerized deployment)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/pitstop.git
   cd pitstop
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

   Example `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   API_KEY=your_custom_api_key_for_endpoints
   BASIC_AUTH_USERNAME=admin
   BASIC_AUTH_PASSWORD=your_secure_password
   ```

---

## 💻 Usage

### Option 1: CLI Mode (Terminal Interface)

Run the interactive chatbot in your terminal:

```bash
python main.py
```

**Example interaction:**
```
🚗 PitStop - Automotive Assistant (Type 'exit' to quit)

You: My car makes a grinding noise when I brake
🤖 PitStop: 🔊 Noise Detected: Grinding. 🟠 Severity: Moderate.
🔧 Likely Causes: Worn brake pads or damaged rotors.
🚦 Next Steps: Inspect brake pads, check rotor condition, see a mechanic soon.
```

### Option 2: API Mode (FastAPI Server)

Start the REST API server:

```bash
python main.py serve --host 0.0.0.0 --port 8002
```

Or use Uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8002 --reload
```

The API will be available at:
- **API Base**: `http://localhost:8002`
- **API Docs**: `http://localhost:8002/docs` (protected by Basic Auth)
- **Health Check**: `http://localhost:8002/health`
- **Web UI**: `http://localhost:8002/` (protected by Basic Auth)

### Option 3: Docker (Recommended for Production)

```bash
# Build and run with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

---

## 🔌 API Endpoints

### 1. Chat Endpoint (Streaming)

**POST** `/chat`

Stream AI responses in real-time using Server-Sent Events (SSE).

**Headers:**
```http
Content-Type: application/json
X-API-Key: your_api_key_here
```

**Request Body:**
```json
{
  "text": "My check engine light is on with code P0420"
}
```

**Response:** (SSE stream)
```
data: 🚨 DTC P0420: Catalyst System Issue.
data: It might affect emissions but is generally safe to drive today.
data: 🔧 Basic Checks: Inspect oxygen sensors, check for exhaust leaks.
```

### 2. Health Check

**GET** `/health`

**Headers:**
```http
X-API-Key: your_api_key_here
```

**Response:**
```json
{
  "status": "✅ OK",
  "service": "PitStop API"
}
```

---

## 🌐 Web Interface

Access the modern chat interface by navigating to `http://localhost:8002/` in your browser.

**Features:**
- Real-time streaming responses
- Auto-scroll to latest messages
- Connection status indicator
- Responsive design for mobile and desktop
- API key configuration in-browser

---

## 🔐 Security

PitStop implements multiple layers of security:

1. **API Key Authentication**: All API endpoints require a valid `X-API-Key` header
2. **Basic Authentication**: Web UI and documentation endpoints protected with username/password
3. **Environment Variables**: Sensitive credentials stored in `.env` files (never committed to Git)
4. **CORS Configuration**: Configurable cross-origin resource sharing

**Important**: Always use HTTPS in production and never commit `.env` files to version control.

---

## 🛠️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | ✅ Yes |
| `API_KEY` | Custom API key for endpoint authentication | ✅ Yes |
| `BASIC_AUTH_USERNAME` | Username for Basic Auth | ✅ Yes |
| `BASIC_AUTH_PASSWORD` | Password for Basic Auth | ✅ Yes |

### Customizing the AI Prompt

Edit the `PROMPT_SYSTEM` variable in `main.py` to customize the assistant's behavior, tone, and expertise.

---

## 📦 Dependencies

- **FastAPI** - Modern web framework for building APIs
- **OpenAI** - GPT-4o-mini integration
- **Uvicorn** - ASGI server
- **Langdetect** - Automatic language detection
- **Pydantic** - Data validation
- **Python-dotenv** - Environment variable management

---

## 🐛 Troubleshooting

### Common Issues

**Problem**: `ModuleNotFoundError: No module named 'openai'`
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Problem**: API returns 403 Forbidden
```bash
# Solution: Check your API key in the X-API-Key header
curl -H "X-API-Key: your_key" http://localhost:8002/health
```

**Problem**: Docker container won't start
```bash
# Solution: Check logs for errors
docker-compose logs app
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

👥 Author
Developed by Rima Alaya

Created as part of an internship project for WayCare at XELERO
Contributions to the WayCare intelligent vehicle management solution
Built with ❤️ for safer, smarter driving

---

## 📞 Support

For questions, issues, or feature requests:
- 📧 Email: rimaalaya76@gmail.com
- - 📚 Documentation: [API Docs](http://localhost:8002/docs)

---

## 🚀 Roadmap

- [ ] Add support for more languages (Spanish, German, Italian)
- [ ] Integrate with vehicle OBD-II data
- [ ] Mobile app development
- [ ] Voice input/output support
- [ ] Integration with automotive databases for more accurate diagnostics
- [ ] User authentication and conversation history

---

**Made with 🔧 by Rima - Driving Innovation in Automotive AI**

