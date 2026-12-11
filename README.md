# Marin Kitagawa Discord Bot

An AI-powered Discord bot with **Marin Kitagawa** voice. Marin can listen to users in Discord voice channels, recognize speech, generate AI responses, and reply using text-to-speech.

This project is designed to be **self-hosted**. Each user must create and configure their own Discord bot application and provide their own API credentials.

## Features

- **Speech Recognition:** Converts user speech into text using Groq Whisper.
- **AI Conversation:** Generates natural Japanese responses using Groq LLM.
- **Indonesian Translation:** Provides Indonesian translations of AI responses.
- **Text-to-Speech:** Generates speech using Fish Audio API.
- **Voice Activity Detection:** Detects speech and silence using WebRTC VAD.
- **Discord Voice Integration:** Receives and plays audio directly in voice channels.
- **Conversation History:** Maintains conversational context.
- **Logging:** Records application activity in the console and log files.

## Technology Stack

| Technology             | Purpose                          |
| ---------------------- | -------------------------------- |
| Python 3.12            | Main programming language        |
| discord.py             | Discord bot integration          |
| discord-ext-voice-recv | Receiving voice audio            |
| DAVE                   | Discord voice encryption support |
| WebRTC VAD             | Voice activity detection         |
| Groq Whisper           | Speech-to-text                   |
| Groq LLM               | AI conversation                  |
| Fish Audio API         | Text-to-speech                   |
| FFmpeg                 | Audio processing and playback    |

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
├── .gitignore
├── requirements.txt
├── README.md
├── privacyPolicy.md
└── termOfService.md
```

## Requirements

Before installing the bot, make sure you have:

- Python 3.12
- FFmpeg
- A Discord account
- A Discord Bot Application and Bot Token
- A Groq API Key
- A Fish Audio API Key

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/RizzSprd/marin-discord-bot.git
cd marin-discord-bot
```

### 2. Create Your Own Discord Bot

Each user must create their own Discord application. Do not use someone else's bot token.

1. Open the [Discord Developer Portal](https://discord.com/developers/applications).
2. Log in to your Discord account.
3. Click **New Application**.
4. Enter an application name, for example `Marin`.
5. Accept the terms and create the application.
6. Open the **Bot** section from the left sidebar.
7. Click **Reset Token** or **View Token** to obtain your bot token. Copy and keep it somewhere safe.
8. Under **Bot**, configure the bot profile as desired.

#### Configure Installation Settings

1. Open the **Installation** section.

2. Under Installation Contexts, enable **Guild Install**.

3. Under Default Install Settings for Guild Install, select these OAuth2 scopes:

   - `bot`
   - `applications.commands`

4. Select the bot permissions required for the project:

   - View Channels
   - Send Messages
   - Read Message History
   - Connect
   - Speak

5. Save your changes.

#### Invite Your Bot to Your Server

1. Open the **Installation** section.
2. Find the Guild Install installation link.
3. Open the link in your browser.
4. Select the Discord server where you have permission to add bots.
5. Authorize the application.

Your own Discord bot should now be added to your server.

**Important:** Keep your Discord Bot Token private. Never publish it.

### 3. Obtain API Credentials

This project requires API credentials from two external services.

**Groq API**

1. Visit [Groq Console](https://console.groq.com/).
2. Sign in or create an account.
3. Open the API Keys section.
4. Generate a new API key.
5. Copy the key and keep it private.

**Fish Audio API**

1. Visit [Fish Audio](https://fish.audio/).
2. Sign in or create an account.
3. Obtain your API key from your account settings.
4. Prepare a Reference ID that your account is authorized to use.
5. Keep your API key private.

The Fish Audio Reference ID identifies the voice used for speech generation. Its accessibility depends on the voice's availability and permissions.

### 4. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install FFmpeg

Install FFmpeg and make sure it is accessible through your system PATH.

Verify the installation:

```bash
ffmpeg -version
```

If the command is recognized, FFmpeg is ready to use.

### 7. Configure Environment Variables

Create a `.env` file like this:

```env
DISCORD_TOKEN=your_discord_bot_token
GUILD_ID=your_discord_server_id
GROQ_API_KEY=your_groq_api_key
FISH_API_KEY=your_fish_audio_api_key
```

Replace the placeholder values with your own credentials.

**How to obtain your Discord Server ID:**

1. Open Discord Settings.
2. Go to Advanced.
3. Enable Developer Mode.
4. Right-click your Discord server icon.
5. Select Copy Server ID.

**Important:**

- Do not share your `.env` file.
- Do not upload your API keys or Discord token to GitHub.
- Use API credentials belonging to your own accounts.
- Make sure your Fish Audio Reference ID is accessible using your configured API key.

### 8. Run the Bot

```bash
python main.py
```

If the configuration is correct, your bot should connect to Discord.

## Discord Commands

| Command     | Description                                  |
| ----------- | -------------------------------------------- |
| `/join`     | Makes Marin join your current voice channel. |
| `/leave`    | Makes Marin leave the voice channel.         |
| `/deafen`   | Stops Marin from listening to voice audio.   |
| `/undeafen` | Allows Marin to listen again.                |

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

## Self-Hosting Notes

This project is designed for independent self-hosting.

Each user is responsible for:

- Creating and maintaining their own Discord Bot Application.
- Providing their own Discord Bot Token.
- Providing their own Groq API Key.
- Providing their own Fish Audio API Key.
- Managing their own API usage and costs.

Each running instance uses the credentials configured in its own `.env` file.

Do not run multiple instances using the same Discord Bot Token at the same time. Separate installations should use separate Discord applications and bot tokens.

The project maintainer does not provide shared API access or hosting.

## Privacy and Terms

Please read the following documents before using the bot:

- [Privacy Policy](privacyPolicy.md)
- [Terms of Service](termOfService.md)

## License

This project is currently under development.