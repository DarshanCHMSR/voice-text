import os
import logging
import threading
from typing import Optional, Dict, Any
from faster_whisper import WhisperModel
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)

class WhisperService:
    _instance = None
    _lock = threading.Lock()
    _model = None

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(WhisperService, cls).__new__(cls)
            return cls._instance

    def __init__(self):
        # Prevent re-initialization if already instantiated
        if self._model is not None:
            return

        self.model_size = os.getenv("WHISPER_MODEL", "small")
        self.device = os.getenv("WHISPER_DEVICE", "cpu")
        self.compute_type = os.getenv("WHISPER_COMPUTE_TYPE", "int8")
        
        logger.info(f"Initializing WhisperService with model: {self.model_size}, device: {self.device}, compute_type: {self.compute_type}")
        
        try:
            with self._lock:
                if self._model is None:
                    logger.info("Loading Faster-Whisper model into memory. This may take a moment...")
                    self._model = WhisperModel(
                        self.model_size,
                        device=self.device,
                        compute_type=self.compute_type
                    )
                    logger.info("Faster-Whisper model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {str(e)}")
            self._model = None
            raise RuntimeError(f"Model initialization failed: {str(e)}")

    def transcribe_audio(self, audio_path: str, language: Optional[str] = None) -> Dict[str, Any]:
        """
        Transcribes the given audio file using Faster-Whisper.
        """
        if self._model is None:
            raise RuntimeError("Whisper model is not initialized.")

        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found at: {audio_path}")

        logger.info(f"Starting transcription for {audio_path}. Language: {language or 'auto'}")
        
        try:
            segments, info = self._model.transcribe(
                audio_path,
                language=language,
                beam_size=5,
                vad_filter=True,
                vad_parameters=dict(min_silence_duration_ms=500)
            )

            # Segments is a generator, so we need to iterate over it
            transcript_text = ""
            for segment in segments:
                transcript_text += segment.text + " "

            result = {
                "success": True,
                "language": info.language,
                "language_probability": info.language_probability,
                "duration": info.duration,
                "transcript": transcript_text.strip()
            }
            logger.info(f"Transcription completed successfully. Duration: {info.duration:.2f}s, Detected Language: {info.language}")
            return result
            
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            raise e

# Create a singleton instance to be imported by routes
def get_whisper_service() -> WhisperService:
    return WhisperService()
