from transcriber import Transcriber
from subtitle import create_srt


INPUT_FILE = "input/test.mp4"
OUTPUT_FILE = "output/test_ja.srt"


def main():
    transcriber = Transcriber(model_size="base")

    segments, info = transcriber.transcribe(
        INPUT_FILE,
        language="ja"
    )

    print(f"\nDetected language: {info.language}")
    print(f"Language probability: {info.language_probability:.2%}\n")

    create_srt(segments, OUTPUT_FILE)

    print("\nDone!")


if __name__ == "__main__":
    main()