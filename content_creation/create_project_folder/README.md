# README

## What is this?

This is my simple Python script that I use to create my folder structure when I create content

### Requirements

[UV Project and Package manager](https://docs.astral.sh/uv/)

#### Dependencies

- python-dotenv
- ruff

### Usage

```bash
uv main.py <project_title> --livestream
```

Where

- <project_title>**(required)**: name of the project
- `-l` or `--livestream` *(optional)*: if the project was part of a livestream or not

Notes:

Don't forget to set the `CHANNEL_PATH` environment variable where you would like to save the folder structure, this can be set in the `.env` file or it can be done via the terminal using `export CHANNEL_PATH="..."`
