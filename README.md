# AI for EL Market

This repository contains research code, prompts, and generated artifacts for applying large language models to electricity market rule understanding, strategy refinement, code generation, and evaluation.

## Repository Structure

- `cot/`: core prompting, extraction, refinement, reflection, and analysis scripts
- `model_result/`: generated strategy/code/model artifacts kept for inspection and comparison
- `data/`: local datasets for experiments; ignored by Git and not published by default

## Getting Started

1. Create a Python virtual environment.
2. Install the Python packages required by the scripts you plan to run. Common dependencies in this repo include `openai`, `anthropic`, `google-genai`, `dashscope`, `volcenginesdkarkruntime`, `httpx`, `numpy`, `pandas`, `playwright`, and `beautifulsoup4`.
3. For scripts that read SiliconFlow configuration, copy `cot/utils/config.example.json` to `cot/utils/config.json` and fill in your own credentials.
4. For scripts with `API_KEY = "YOUR_API_KEY"`, replace the placeholder with your own key or adapt them to read from environment variables before running.

## Notes

- This public snapshot was sanitized before publication and does not include the original private Git history.
- Large local datasets remain in `.gitignore` to keep the repository lightweight and GitHub-compatible.

## License

MIT
