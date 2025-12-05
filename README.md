# Podcastor Project

Podcastor is an AI-powered podcast generator that allows users to ask a single question or select a topic and generates an audio podcast in response to the user input.

## Features

- **AI-Powered Script Generation**: Uses PydanticAI with OpenAI GPT-4o-mini to generate structured podcast scripts
- **Text-to-Speech**: Converts generated scripts to audio using Edge TTS
- **Simple CLI Interface**: Easy-to-use command-line interface

## Installation

To install the project dependencies, use the following command:

```bash
uv install
```

## Configuration

Set your OpenAI API key as an environment variable:

```bash
export OPENAI_API_KEY='your-api-key-here'
```

or create a `.env` file containing this config.

## Usage

To generate a podcast, run the following command:

```bash
uv run python -m podcastor.main "Your topic or question"
```

This will:
1. Generate a structured podcast script with title, introduction, main content, and conclusion
2. Convert the script to an audio file using Edge TTS

Check the console output for the generated file paths.


**Usage:**
```bash
Usage: python -m podcastor.main [OPTIONS] TOPIC [DURATION_MINUTES]                                                                                                          
                                                                                                                                                                             
 Generate a podcast from user input.                                                                                                                                         
                                                                                                                                                                             
 Example:    
 python -m podcastor.main "What is quantum computing?" 5 --skip-audio                               
                                                                                                                                                                             
╭─ Arguments ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ *    topic                 TEXT                The topic or question for the podcast [required]                                                                           │
│      duration_minutes      [DURATION_MINUTES]  Duration of the podcast in minutes [default: 1]                                                                            │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --skip-audio                  Skip audio generation                                                                                                                       │
│ --install-completion          Install completion for the current shell.                                                                                                   │
│ --show-completion             Show completion for the current shell, to copy it or customize the installation.                                                            │
│ --help                        Show this message and exit.                                                                                                                 │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```


## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.