# uv-hello-world

This is a simple command line application that prints `"Hello, World!"`.

If you do not have `uv` installed, follow the instructions for your operating system at [docs.astral.sh/uv](https://docs.astral.sh/uv/).

```bash
uv --version
# uv 0.8.13 (ede75fe62 2025-08-21)
```

Configure the virtual environment and install dependencies.

```bash
uv venv
source .venv/bin/activate
uv sync
```

Run the application.

```bash
uv run uv-hello-world
# INFO: Hello, World!
# INFO: The system time is 2025-08-27 10:46:32.550914
```
