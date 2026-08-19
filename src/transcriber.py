from faster_whisper import WhisperModel


class Transcriber:
    def __init__(self, model_size="small"):
        print("Loading Whisper model...")

        self.model = WhisperModel(
            model_size,
            device="cuda",
            compute_type="int8"
        )

    def transcribe(self, file_path, language="ja"):
        print("Starting transcription...")

        segments, info = self.model.transcribe(
            file_path,
            language=language,
            vad_filter=True
        )

        return segments, info