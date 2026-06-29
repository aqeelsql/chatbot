````markdown
# Terminal AI Chatbot using OpenRouter

A simple terminal-based AI chatbot built with Python and the OpenRouter API.

## Features

- Terminal chat interface
- Conversation history
- Uses OpenRouter API
- Easy to configure using environment variables

## Requirements

- Python 3.10+
- OpenRouter API Key

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/chatbot.git
cd chatbot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-oss-20b:free
```

## Run

```bash
python chatbot.py
```

## Example

```
==================================================
Terminal AI Chatbot using OpenRouter
Type 'exit' to quit
==================================================

You: Hello

Bot: Hello! How can I help you today?

You: Explain recursion.

Bot: Recursion is a programming technique where a function calls itself...
```

Type `exit` to end the chatbot.

## Project Structure

```
chatbot/
│── chatbot.py
│── requirements.txt
│── README.md
```

## Technologies Used

- Python
- Requests
- Python Dotenv
- OpenRouter API

## License

This project is created for learning and educational purposes.
````
