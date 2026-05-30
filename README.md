# JARVIS (Local macOS Assistant)

JARVIS is a fully local AI desktop assistant for macOS.

## Features
- Local LLM chat through Ollama
- Intent-to-tool execution engine
- SQLite memory for notes, commands, workflows, and settings
- Glassmorphism PyQt6 desktop UI
- Optional voice input (faster-whisper) and macOS TTS (`say`)
- Plugin architecture for custom tools

## Quick Start
1. Ensure Ollama is installed and running.
2. Run setup:
   ./setup.sh
3. Start app:
   python ai.py

## Tests
python -m pytest tests -v
