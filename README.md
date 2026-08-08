# Spinner

A simple Python command-line spinner utility for adding progress feedback to terminal scripts.

## What this project does

`Spinner` provides a lightweight animated terminal spinner with a customizable message and frame set. It runs in a background thread and can be started and stopped cleanly from Python code.

## Why this project is useful

- Adds visual progress feedback to console scripts
- Works with built-in animation frame sets
- Supports custom frame sequences
- Uses only the Python standard library

## Getting started

### Requirements

- Python 3.7 or later

### Installation

There is no package to install. Import the `Spinner` class directly from `spinner.py` in your project.

```python
from spinner import Spinner
```

### Basic usage

```python
from spinner import Spinner
import time

spinner = Spinner()
spinner.start()

try:
    # Replace this with your long-running work
    time.sleep(3)
finally:
    spinner.stop("Done")
```

### Using custom frames

```python
from spinner import Spinner
import time

custom_frames = ["[    ]", "[=   ]", "[==  ]", "[=== ]", "[====]", "[ ===]", "[  ==]", "[   =]"]
spinner = Spinner(frames=custom_frames, message="Processing")
spinner.start()

try:
    time.sleep(3)
finally:
    spinner.stop("Complete")
```

### Built-in frame names

`Spinner` supports the following preset frame names:

- `classic`
- `ball`
- `arrow`
- `braille`
- `bar`

Example:

```python
spinner = Spinner(frames="classic", message="Loading")
```

## Where to get help

If you run into issues, use the repository issue tracker for this project.

## Who maintains and contributes

This project is maintained by the repository contributors. Contributions are welcome via pull requests.

If this repository includes a `CONTRIBUTING.md` file, please follow that document when submitting changes.
