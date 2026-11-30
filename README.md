# AI Text Summarizer

A Python-based AI application that summarizes user-provided text using the Groq API and an OpenAI-compatible SDK.

## Features

- Generate Short, Medium, and Detailed summaries.
- Uses Groq API for AI-powered text summarization.
- Simple and user-friendly command-line interface.
- Validates empty user input.
- Handles API errors such as rate limits, authentication failures, timeouts, connection errors, and invalid model names.
- Separates application logic into Python modules.

## Technologies Used

- Python
- Groq API
- OpenAI Python SDK
- python-dotenv

## Project Structure

```text
ai_text_summarization_mini_project/
│
├── main.py
├── text_summarizer.py
├── .env
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Bharathi6401/ai_text_summarization_mini_project.git
```

2. Navigate to the project directory:

```bash
cd ai_text_summarization_mini_project
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install openai python-dotenv
```

## API Configuration

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the Groq developer console.

Never commit your `.env` file or expose your API key publicly.

## Usage

Run the application:

```bash
python main.py
```

Choose your preferred summary length:

1. Short
2. Medium
3. Detailed

Enter the text you want to summarize. The application generates and displays the AI summary.

## Error Handling

The application handles:

- API rate limit errors
- Invalid API key errors
- Invalid model errors
- API timeout errors
- API connection errors
- Empty user input

## Learning Outcomes

Through this project, I practiced:

- Integrating an LLM API with Python.
- Working with environment variables.
- Writing reusable Python functions.
- Using exception handling for API failures.
- Validating user input and API responses.
- Organizing Python applications using modular architecture.

## Author

**Bharathi**

GitHub: https://github.com/Bharathi6401