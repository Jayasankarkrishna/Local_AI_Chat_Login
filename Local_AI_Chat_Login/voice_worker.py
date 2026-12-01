"""Generate one speech file in a separate process."""
from pathlib import Path
import sys

if __name__ == "__main__":
    import pyttsx3

    text = sys.stdin.read()
    output = Path(sys.argv[1])
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.save_to_file(text, str(output))
    engine.runAndWait()
    engine.stop()
