# AI Customer Email Assistant

An AI-powered application designed to analyse customer emails, identify important and overlooked messages, and generate professional email replies using Large Language Models.

## Project Overview

The application provides two major capabilities:

1. **AI Email Assistant:** Analyses incoming emails based on category, sentiment, and urgency, and generates suitable reply drafts.
2. **Intelligent Email Monitoring:** Connects to Gmail, periodically monitors the inbox, and identifies important, unread, unanswered, and overdue emails.

All AI-generated responses are saved as Gmail drafts. A human must review and explicitly approve a draft before the application sends it.

## Technology Stack

- Python
- LangChain
- Large Language Models (LLM)
- Pydantic
- Gmail API
- OAuth 2.0
- APScheduler
- FastAPI
- JSON-based local storage

## Project Development

The application is being developed feature by feature using Git feature branches.

## Current Progress

- [x] F01 – Project Setup (initial implementation)

## Project Structure

The application follows a modular architecture separating AI processing, email integration, monitoring, business logic, and API development.

## Execution

```bash
python -m app.main
```

## Security

- Gmail authentication through OAuth 2.0.
- Credentials and tokens are excluded from Git.
- AI-generated emails are never sent without explicit human approval.

## License

To be decided.