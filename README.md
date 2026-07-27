# AI for EL Market

This repository contains research code, prompts, and generated artifacts for applying large language models to electricity market rule understanding, strategy refinement, code generation, and evaluation.

## Repository Structure

- `cot/`: core prompting, extraction, refinement, reflection, and analysis scripts
- `model_result/`: generated strategy/code/model artifacts kept for inspection and comparison
- `data/`: local datasets for experiments; distributed separately because some files exceed GitHub's regular file-size limits

## Data

The `data/` directory is provided as a separate archive instead of being stored directly in Git.

- Download: [code-public-data.zip](https://drive.google.com/file/d/1fxgKDS_UZLLmXHj6jht5maAx-BVessf0/view?usp=sharing)
- Format: single ZIP archive
- Note: extract the archive beside this repository or merge its `data/` folder back into the project root before running data-dependent scripts

## Getting Started

1. Create a Python virtual environment.
2. Install the Python packages required by the scripts you plan to run. Common dependencies in this repo include `openai`, `anthropic`, `google-genai`, `dashscope`, `volcenginesdkarkruntime`, `httpx`, `numpy`, `pandas`, `playwright`, and `beautifulsoup4`.
3. For scripts that read SiliconFlow configuration, copy `cot/utils/config.example.json` to `cot/utils/config.json` and fill in your own credentials.
4. For scripts with `API_KEY = "YOUR_API_KEY"`, replace the placeholder with your own key or adapt them to read from environment variables before running.

## Notes

- This public snapshot was sanitized before publication and does not include the original private Git history.
- Large local datasets remain outside the Git repository to keep the codebase lightweight and GitHub-compatible.

## License

MIT
