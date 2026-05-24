# llm-data-chat

A full-stack web application that allows you to upload structured data (CSV) or unstructured documents (PDF) and have a conversation with the content using OpenAI's GPT models.

I built this to solve the problem of manually searching through large spreadsheets or long research papers. It is a simple, dark-themed tool that makes data extraction as easy as asking a question.

### Features

*   **File Support**: Upload and process CSV and PDF files instantly.
*   **Intelligent Chat**: Uses GPT-3.5-turbo to provide context-aware answers.
*   **Clean UI**: A dark-mode friendly interface built with vanilla JavaScript.
*   **Ready to Deploy**: Includes configuration for one-click deployment on Render.

### Tech Stack

*   **Frontend**: HTML5, CSS3, Vanilla JavaScript
*   **Backend**: Python Flask
*   **LLM**: OpenAI API
*   **Data Processing**: Pandas, PyPDF2

### How it Works

```mermaid
graph TD
    A[User] -->|Uploads File| B[Flask Backend]
    B -->|Extracts Text| C[Data Context]
    A -->|Asks Question| B
    B -->|Context + Question| D[OpenAI API]
    D -->|Generated Response| B
    B -->|Reply| A
```

### Local Setup

1.  Clone the repo: `git clone https://github.com/Iss4mDev/llm-data-chat`
2.  Install dependencies: `pip install -r requirements.txt`
3.  Add your `OPENAI_API_KEY` to a `.env` file.
4.  Run the app: `python app.py`

### Deployment

This project is configured for [Render](https://render.com). Just connect your GitHub repo, add your API key to the environment variables, and it will be live in minutes.

[Live Demo Placeholder](https://llm-data-chat.onrender.com)
