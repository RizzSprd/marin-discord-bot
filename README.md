# Marin Discord Bot

AI-powered Discord voice bot featuring **Marin Kitagawa**. This bot can listen to users in a Discord voice channel, recognize speech, generate AI responses, and reply using voice.

## Features

- **Speech Recognition:** Converts user speech into text using Groq Whisper.
- **AI Conversation:** Generates natural Japanese responses using Groq LLM.
- **Indonesian Translation:** Provides Indonesian translations of AI responses.
- **Text-to-Speech:** Generates Marin's voice using Fish Audio API.
- **Voice Activity Detection:** Detects speech and silence using WebRTC VAD.
- **Discord Voice Integration:** Receives and plays audio directly in voice channels.
- **Conversation History:** Maintains conversational context.
- **Logging:** Records application activity in console and log files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| discord.py | Discord bot integration |
| discord-ext-voice-recv | Receiving voice audio |
| DAVE | Discord voice encryption support |
| WebRTC VAD | Voice activity detection |
| Groq Whisper | Speech-to-text |
| Groq LLM | AI conversation |
| Fish Audio API | Text-to-speech |
| FFmpeg | Audio processing and playback |
| SQLite | Local database |

## Project Structure

```text
marin-discord-bot/
│
├── ai/
│   ├── __init__.py
│   ├── speechToText.py
│   ├── aiConversation.py
│   └── conversationHandler.py
│
├── voice/
│   ├── __init__.py
│   ├── audioReceiver.py
│   ├── audioConfig.py
│   ├── audioRecorder.py
│   ├── audioPlayer.py
│   └── ttsClient.py
│
├── data/
│   └── marin.db
│
├── logs/
│   └── marin.log
│
├── logConfig.py
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── privacyPolicy.md
└── termOfService.md
```

## Requirements

- Python 3.12
- FFmpeg
- Discord Bot Token
- Groq API Key
- Fish Audio API Key
- Fish Audio Reference ID

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RizzSprd/marin-discord-bot.git
cd marin-discord-bot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg and make sure it is accessible through the system PATH.

### 5. Configure environment variables

Create a `.env` file based on `.env.example`.

```env
DISCORD_TOKEN=your_discord_bot_token
GUILD_ID=your_discord_server_id
GROQ_API_KEY=your_groq_api_key
FISH_API_KEY=your_fish_audio_api_key
FISH_REFERENCE_ID=your_fish_audio_reference_id
```

Do not share or upload your `.env` file.

### 6. Run the bot

```bash
python main.py
```

## Discord Commands

| Command | Description |
|---|---|
| `/join` | Makes Marin join your current voice channel. |
| `/leave` | Makes Marin leave the voice channel. |
| `/deafen` | Stops Marin from listening to voice audio. |
| `/undeafen` | Allows Marin to listen again. |
| `/audio_status` | Displays audio reception statistics. |

## Conversation Pipeline

```text
Discord Voice Channel
        |
        v
   Audio Receiver
        |
        v
  WebRTC VAD
        |
        v
   Audio Recorder
        |
        v
   Groq Whisper
   (Speech-to-Text)
        |
        v
     Groq LLM
  (AI Conversation)
        |
        v
   Fish Audio API
   (Text-to-Speech)
        |
        v
   FFmpeg Playback
        |
        v
   Discord Voice
```

## Privacy and Terms

Please read the following documents before using the bot:

- [Privacy Policy](privacyPolicy.md)
- [Terms of Service](termOfService.md)

## License

This project is currently under development.