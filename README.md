# Weetho - AI Weather Assistant

A smart weather application that helps users decide what to wear based on real-time weather data. Built with AI capabilities using Ollama and Gradio.

## Features

- 🤖 AI-powered conversational interface using Ollama
- 🌦️ Real-time weather data fetching via WeatherAPI
- 👕 Smart clothing recommendations based on weather conditions
- 💬 Natural language interaction with tool calling capabilities
- 🎨 User-friendly web interface built with Gradio

## Prerequisites

- Python 3.8 or higher
- Ollama installed and running (for local LLM model)
- WeatherAPI key (get it from https://www.weatherapi.com/)
- pip (Python package manager)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd ai-app
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Set up your WeatherAPI key:

1. Get your free API key from [WeatherAPI.com](https://www.weatherapi.com/)
2. Open `app.py` and replace the placeholder:
   ```python
   API_KEY = 'your_actual_api_key_here'  # Replace 'key' with your actual API key
   ```

### Set up Ollama:

1. Download and install [Ollama](https://ollama.ai/)
2. Pull the required model:
   ```bash
   ollama pull qwen3
   ```
3. Start the Ollama server (it typically runs on localhost:11434)

## Running the Application

1. **Activate the virtual environment (if not already activated):**
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Access the web interface:**
   - The application will launch a Gradio interface 
   - Typically available at `http://localhost:7860`
   - Open this URL in your web browser

## Usage

1. Once the interface loads, you can start chatting with Weetho
2. Ask questions like:
   - "What should I wear in Alexandria today?"
   - "What's the weather like in New York?"
   - "Is it going to rain tomorrow?"
3. The app will fetch real-time weather data and provide personalized clothing recommendations

## Project Structure

```
ai-app/
├── app.py              # Main application file with AI logic
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Troubleshooting

- **"Connection refused" error**: Make sure Ollama server is running
- **"Invalid API key" error**: Check that you've correctly added your WeatherAPI key
- **Model not found error**: Run `ollama pull qwen3` to download the model
- **Port already in use**: Gradio will automatically use an alternate port if 7860 is busy

## Requirements

All dependencies are listed in `requirements.txt` including:
- `ollama` - Local LLM framework
- `gradio` - Web UI framework
- `requests` - HTTP library for API calls

## License

This project is part of the Gen-AI Bootcamp.
