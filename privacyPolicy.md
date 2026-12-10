# Privacy Policy

**Last Updated: December 11, 2026**

## 1. Introduction

This Privacy Policy explains how Marin Discord Bot collects, processes, and handles information when users interact with the bot.

Marin Discord Bot is an unofficial AI-powered Discord voice bot featuring Marin Kitagawa. The project is developed for entertainment and experimentation with AI and voice technologies.

By using the bot, you acknowledge the data processing practices described in this policy.

## 2. Information We Process

When you interact with Marin Discord Bot, the following information may be processed:

### 2.1 Discord Information

- Discord user ID, used to identify voice participants.
- Discord username, used for speaker identification in application logs.
- Discord server and voice channel information required for bot operation.

### 2.2 Audio Data

When a user speaks in a voice channel where the bot is active:

- Audio streams are received by the bot.
- Voice Activity Detection (VAD) identifies speech and silence.
- Detected speech is temporarily recorded into audio files.
- Audio recordings are sent to Groq for speech recognition.
- Temporary audio files are intended to be deleted after processing.

### 2.3 Transcription and AI Responses

The bot processes recognized speech to generate conversational responses.

This may involve:

- Transcribed text from user speech.
- AI-generated Japanese responses.
- Indonesian translations of generated responses.
- Temporary conversation context used to maintain conversational continuity.

Conversation history is maintained in application memory. The current implementation does not intentionally persist conversation transcripts in the SQLite database.

## 3. Third-Party Services

Marin Discord Bot relies on third-party services to provide its functionality.

### 3.1 Discord

Discord provides the platform for bot interaction, voice communication, and server identification.

### 3.2 Groq

Groq is used for:

- Speech-to-text processing through Whisper.
- Generating AI conversational responses through a language model.

Audio recordings and transcribed text may be transmitted to Groq as part of these operations.

### 3.3 Fish Audio

Fish Audio is used to generate synthesized speech from AI-generated text.

Japanese response text is transmitted to Fish Audio to produce voice output.

The developer does not control how third-party providers independently process information. Their respective privacy policies and terms of service apply.

## 4. Data Storage and Retention

The bot uses temporary storage for audio processing and application operation.

- Temporary audio recordings are intended to be deleted after processing.
- Generated speech files are intended to be deleted after playback.
- Application logs may contain operational events, timestamps, error information, and Discord usernames.
- Conversation context is maintained temporarily in application memory.
- API credentials are stored locally in environment variables and should never be shared publicly.

The bot does not intentionally store complete conversation transcripts as a persistent conversation history.

Actual retention may be affected by technical errors, incomplete cleanup, backups, or third-party service policies.

## 5. Data Sharing

Information is shared with third-party providers only as necessary to operate the bot's features.

| Provider | Information processed | Purpose |
|---|---|---|
| Discord | Discord account and voice communication data | Bot interaction |
| Groq | Audio recordings and transcribed text | Speech recognition and AI responses |
| Fish Audio | AI-generated response text | Voice generation |

The developer does not intentionally sell users' personal information.

## 6. Data Security

Reasonable measures are taken to protect the bot's configuration and operational data.

These measures include:

- Storing API credentials in environment variables.
- Excluding `.env` files from the public Git repository.
- Avoiding intentional storage of complete conversation transcripts.
- Using temporary files for audio processing.

However, no software system or internet transmission method can be guaranteed to be completely secure.

## 7. User Responsibilities

Users should:

- Be aware that audio is processed when interacting with the bot.
- Avoid sharing passwords, financial information, or other sensitive personal information through voice conversations.
- Respect the privacy of other participants in the Discord voice channel.
- Follow Discord's Terms of Service and applicable third-party service policies.

## 8. Children's Privacy

The bot is not specifically designed to collect personal information from children.

Users should comply with Discord's minimum age requirements and applicable local laws when using the bot.

## 9. Changes to This Privacy Policy

This Privacy Policy may be updated as the project develops or its data processing practices change.

The latest version will be published in this GitHub repository. Users are encouraged to review it periodically.

## 10. Contact

For questions, concerns, or requests regarding this Privacy Policy, please contact the project developer through the contact information provided in the GitHub repository.

---

**Marin Discord Bot**  
An independent fan-made AI Discord bot project.