# AI Voice Receptionist

An automated AI voice receptionist built with Python and n8n. This project allows a computer to act as a receptionist by:
1. Recording audio from the user's microphone.
2. Transcribing the voice to text using OpenAI's Whisper model.
3. Sending the transcription to an n8n webhook for processing (e.g., booking appointments, checking a calendar, or generating AI responses).
4. Receiving the response from the n8n webhook.
5. Reading the AI's response aloud using a local Text-to-Speech (TTS) engine.

## Features
- **Speech-to-Text:** Uses `openai-whisper` for highly accurate, local voice transcription.
- **Workflow Automation:** Integrates seamlessly with n8n for easily configurable business logic without touching complex code.
- **Text-to-Speech:** Uses `pyttsx3` for simple, offline voice generation.
- **Fire-and-Wait Architecture:** The Python script acts as a smart terminal, deferring all complex logic to the n8n workflow.

## Prerequisites
- **Python 3.10+**
- **FFmpeg** installed and added to your system PATH (required by Whisper).
- An active **n8n** instance (local or cloud).

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/ai-voice-receptionist.git
   cd ai-voice-receptionist
   ```

2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure your n8n workflow:
   - Create a new workflow in n8n.
   - Add a Webhook trigger node (Listen for POST requests).
   - Process the transcription as needed (e.g., integrate with OpenAI or Google Calendar).
   - Check the **Respond** setting on your Webhook trigger is set to **"Using 'Respond to Webhook' Node"**.
   - End the workflow with a **Respond to Webhook** node. Set "Respond With" to "JSON" and formulate a response body like: `{"response": "Your AI text here"}`.

4. Update the Webhook URL:
   - Open `voice_receptionist.py` and replace the `N8N_WEBHOOK_URL` variable with the URL of your n8n webhook.

## Usage

Simply run the main Python script:
```bash
python voice_receptionist.py
```

The script will prompt you to speak, record your audio for a set duration, display the transcription, send it to n8n, wait for the response, and then speak the reply.

## Note
Ensure your microphone is properly configured and accessible by Python.
