# Voice-to-Text Application

A production-ready, completely offline Voice-to-Text web application using FastAPI, Faster-Whisper, and modern vanilla web technologies.

## Features

- **Completely Offline**: Powered by Faster-Whisper, processing runs 100% locally.
- **Microphone Support**: Record audio directly from your browser.
- **File Upload**: Drag and drop audio files (WAV, MP3, M4A, OGG, WEBM).
- **Auto-Language Detection**: Automatically detects the spoken language.
- **Multilingual Support**: English, Indian English, Hindi, Kannada, Tamil, Telugu, Malayalam, Marathi, Bengali.
- **Modern UI**: Glassmorphism design with Dark Mode support and Google Material Symbols.
- **Performant**: Uses INT8 quantization on CPU and VAD filtering to remove silence.

## Requirements

- Python 3.11+
- FFmpeg (Must be installed and added to your system PATH)

## Installation and Execution

1. Ensure Python and FFmpeg are installed.
2. Run the provided batch file:
   ```cmd
   start.bat
   ```
   This will automatically create a virtual environment, install the dependencies, configure FFmpeg, and start the application on port 8001.

3. Open your browser and navigate to: `http://localhost:8001`

## API Documentation

Swagger API documentation is available at `http://localhost:8001/docs`

## Configuration

You can configure the application by editing the `.env` file:
- `WHISPER_MODEL`: e.g., 'small', 'medium', 'large-v3'
- `WHISPER_DEVICE`: 'cpu' (or 'cuda' if GPU is available)
- `WHISPER_COMPUTE_TYPE`: 'int8' (optimized for CPU)

## Project Structure
```
voice-to-text/
├── app/
│   ├── main.py                   # App entry point
│   ├── routes/
│   │   └── transcription.py      # API endpoints
│   ├── services/
│   │   └── whisper_service.py    # Whisper model handling
│   ├── static/
│   │   ├── css/style.css         # UI Styling
│   │   ├── js/app.js             # UI Logic
│   │   └── uploads/              # Temp directory for audio files
│   └── templates/
│       └── index.html            # Web interface
├── requirements.txt              # Dependencies
├── .env                          # Config variables
├── start.bat                     # Windows setup/start script
└── README.md                     # Documentation
```
