# Telegram Bridge for Agent Zero

A production-ready Telegram bot that integrates Agent Zero with Audiobookshelf, Overseerr, and Git-synced notes.

## Features
- **Agent Zero Chat**: Direct interaction with the agent.
- **Smart Notes**: Capture notes with /note or note:, synced to Git and linked to Audiobookshelf progress.
- **ABS Uploads**: Send audiobooks/ebooks directly to Audiobookshelf.
- **Vision Support**: Identify media from photos.

## Setup
1. Clone the repository.
2. Create a .env file based on .env.example.
3. Install dependencies: pip install -r requirements.txt.
4. Run the bridge: python -m src.main

## Deployment
Use the provided systemd service file or supervisor configuration for production deployment.
