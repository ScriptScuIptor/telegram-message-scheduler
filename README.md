# Telegram Message Scheduler

A Python script to schedule and send messages to a Telegram private group from your personal account.

## Features

- Send multiple messages to a Telegram private group at a specified time (Minsk timezone, UTC+3).
- Input year, month, day, hour, and minute separately for scheduling.
- Configurable via `config.json` to avoid hardcoding sensitive data.
- Supports 1–20 messages to comply with Telegram API limits.
- Displays time remaining until message sending.

## Requirements

- Python 3.7+
- Telethon
- Pendulum

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Get your Telegram API credentials from my.telegram.org:

   - `api_id`
   - `api_hash`

3. Create a `config.json` file based on `config.example.json`:

   ```json
   {
     "api_id": YOUR_API_ID,
     "api_hash": "YOUR_API_HASH",
     "phone": "YOUR_PHONE_NUMBER",
     "chat_id": YOUR_CHAT_ID
   }
   ```

4. Get the `chat_id` of your private group using a bot like `@getidsbot` or by running a separate script (see Telethon docs).

5. Run the script:

   ```bash
   python send_scheduled_messages.py
   ```

## Usage

1. Run the script.
2. Enter the message text, date/time (year, month, day, hour, minute), and number of messages (1–20).
3. The script will wait until the specified time and send the messages to the group.

## Building an Executable

To create a standalone `.exe` (Windows):

1. Install PyInstaller:

   ```bash
   pip install pyinstaller
   ```

2. Build the executable:

   ```bash
   pyinstaller --onefile send_scheduled_messages.py
   ```

3. Place `config.json` in the same folder as the generated `.exe`.

## Notes

- Ensure your Telegram account is a member of the target group with permission to send messages.
- Avoid sending more than 20 messages per minute to prevent Telegram API rate limits.
- The session file (`session_name.session`) stores your authentication; keep it secure and do not share.

## License

MIT