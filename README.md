# French Tutor

Lightweight, extensible Python project that demonstrates a multi-agent French tutor. The project combines
modular agents, a memory service, audio tools, and a small API layer so you can evaluate spoken or written
French and track learner progress.

Key features

- Parallel agents for grammar, vocabulary, and listening comprehension
- Pluggable speech-to-text: Google Cloud STT, Whisper (if installed), or `speech_recognition` fallback
- Lightweight SQLite memory service to track sessions and mistakes
- Simple CLI and a minimal FastAPI server for audio uploads and evaluations

Repository layout

Top-level files and important folders:

- `french_tutor/` — main package
    - `agent.py`, `cli.py`, `server.py`, `config.py` — core entry points and configuration
    - `agents/` — `grammar.py`, `vocab.py`, `listening.py` (agent implementations)
    - `memory/` — `memory_service.py` (SQLite-based memory service)
    - `tools/` — audio, STT, tokenizer and correction helpers (e.g., `stt_tool.py`, `corrector.py`)
- `requirements.txt` — Python dependencies
- `tests/` — tests (e.g., `tests/test_memory.py`)

Requirements & Installation

Recommended: create and activate a virtual environment (PowerShell example):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Configuration

- `french_tutor/.env` — optional environment variables
- `french_tutor/credentials.json` — local credential file (if used by STT or other tools)
- `.agent_engine_config.json` — agent engine configuration

For Google Cloud integration (optional): set `GOOGLE_APPLICATION_CREDENTIALS` to your service-account JSON path:

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS = 'C:\path\to\service-account.json'
```

Usage

CLI

Show help and available commands:

```powershell
python -m french_tutor.cli --help
```

Analyze an audio file (example):

```powershell
python -m french_tutor.cli analyze-audio --file path\to\sample_audio.wav
```

Run the API server

```powershell
python -m french_tutor.server
# then open http://127.0.0.1:8000/docs
```

Project components

- Agents (`french_tutor/agents`):
    - `grammar.py` — checks grammar, suggests corrections
    - `vocab.py` — vocabulary-focused exercises and checks
    - `listening.py` — listening comprehension and audio-based evaluation
- Memory (`french_tutor/memory/memory_service.py`): stores sessions, mistakes and learner state in SQLite (not implemented yet)
- Tools (`french_tutor/tools`): audio loading, STT wrappers, tokenization and correction utilities

Development

Run tests (requires `pytest` in `requirements.txt`):

```powershell
pytest -q
```

Formatting & linting

Install dev tools as needed and run your formatter (not included by default).

Contributing

Contributions are welcome. Typical workflow:

1. Fork the repo and create a feature branch
3. Open a pull request describing the change

Notes & Next steps

- The project includes fallbacks for STT; for higher-quality transcription use Whisper or a paid STT API.
- The agent architecture is intentionally modular so you can plug in external LLMs or evaluation
    services as needed.

License

This project does not include a license file in the repository. Add a `LICENSE` file if you want to
publish permissive or restrictive license terms.

Contact

If you have questions or need help running the project, open an issue or contact the maintainer.
