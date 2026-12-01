# Local AI Chat with login

A local learning app with a dark chat interface, local accounts, document questions, streamed responses, microphone input, spoken replies, and an installed-model panel.

## Upgrade an existing installation

Stop Streamlit with Ctrl+C. Extract the ZIP and copy the included application files into the existing app folder, replacing older application files. Keep your accounts.sqlite3 in that folder to reuse your login. The ZIP contains no account database.

From that folder run:

```
.venv\Scripts\python.exe -m pip install --upgrade -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## Start on Windows

1. Extract this ZIP to Documents. Open the extracted folder containing app.py.
2. In that folder's Command Prompt or PowerShell terminal run each command separately.

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Open the Local URL printed in the terminal. Choose Create account and enter your own username and a password of at least 8 characters. Then switch to Sign in and use those credentials.

Ollama must be running with these models already downloaded.

```
ollama pull qwen2.5:1.5b
ollama pull all-minilm
```

## Chat and documents

Choose General chat for ordinary questions or Chat with documents to upload PDF, DOCX, UTF-8 TXT, MD, CSV, or JSON files. The application extracts text from PDF pages, Word paragraphs and tables, and text files. Word headers, footers, text boxes, and complex layouts may require additional parsing. Save old .doc files as .docx. Scanned PDF pages need OCR. A file has a 10 MB upload limit in this learning version. Start with a short resume or a few pages on an 8 GB laptop.

Answers use up to three retrieved chunks per question. Broad summaries can miss details in longer documents. Read Supporting passages to check answers and source citations.

The app sends recent conversation messages for follow-up questions. Changing modes or uploaded files starts a new conversation. New chat clears messages and retains the current document index. Sign out clears the session, including uploaded files and the index. Chat history lasts for this browser session and is not saved to disk.

Short answers limits generated length. Streamed text appears as it is produced. Streaming changes when you see text, and model computation can still be slow on your laptop. The app displays elapsed response time. No model API key is needed.

## Local accounts

Your accounts persist in accounts.sqlite3 beside app.py. Passwords use salted scrypt hashes. Usernames are case-insensitive. Parameterized queries and the database's unique username constraint handle duplicate registration safely. Each browser session has its own conversation and vector index.

This is a single-computer learning app. Its login has no email verification, password recovery, or persistent sign-in. The included config binds the server to localhost. A hosted service would need deployment-specific authentication and access-control work. Do not treat this local login as an operating-system account boundary.

## Verification

Automated local checks cover registration, duplicate names, correct and incorrect passwords, login, sign-out, document indexing, and a streamed chat using simulated model responses. Real Ollama speed and answer quality need checking on your Windows laptop.

To stop the app, press Ctrl+C in its terminal.

## Microphone questions

Open Speak your question and allow microphone access in your browser. Record a short question in English, stop recording, and click Transcribe recording. Review or edit the recognized text and click Send voice question. Recording and transcription alone do not send a chat request.

The first transcription downloads the small Whisper tiny.en model from Hugging Face into .speech_models beside app.py. This is separate from your two Ollama models. It uses CPU int8 inference. Downloading requires internet access. After the initial download, speech recognition runs locally. To download ahead of time, run:

```
.venv\Scripts\python.exe -c "from voice import speech_model; speech_model(); print('Voice model ready')"
```

Keep recordings short on an 8 GB laptop. Microphone access works on localhost in a supported browser such as current Chrome or Edge. Recording permissions and transcription accuracy need testing with your actual microphone. This version selects English recognition.

## Spoken replies

Under an assistant message click Listen to reply. A player appears once your Windows system voice has generated an audio file. Click its Play control to hear the answer. The worker uses pyttsx3 with the Windows speech engine. Generation can take several seconds. No additional speech API key is needed. Generated audio is held in the chat session. Temporary synthesis files are removed after use. Restarting, signing out, or clearing the chat removes session audio. New chat resets the recording and transcript draft.

## Your installed models

The sidebar reads Ollama's local model list and shows each model's name, role, and download size. Answer model lists completion-capable models. Search model lists embedding-capable models in document mode. Refresh model list after installing another model.

With your current installation you should see:

| Model | Role |
| --- | --- |
| qwen2.5:1.5b | Answers and general chat |
| all-minilm:latest | Document embeddings and search |
| Whisper tiny.en | English speech recognition, downloaded separately when first used |

The first two appear in Ollama's list. Whisper is managed by faster-whisper. Spoken output uses an installed Windows system voice.

Switching the selected model, chat mode, or documents starts a fresh chat and rebuilds the document index when needed.

## Update verification

Checks with simulated model and audio responses cover model-role filtering, typed chat, edited voice-text submission, playback without another LLM request, session clearing, transcription segment processing, WAV validation, and temporary-file removal. The actual Windows microphone, Whisper download, Windows voice output, and Ollama inference require a test on your computer.
