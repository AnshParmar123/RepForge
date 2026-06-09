# RepForge

`RepForge` is a computer-vision fitness tracker that counts push-ups from a webcam feed using OpenCV and MediaPipe Pose.

## Features

- Real-time pose tracking from your webcam
- Push-up counting based on elbow angle
- Lightweight command-line interface
- Simple project structure that is easy to extend

## Requirements

- Python 3.10 or newer
- A webcam
- macOS, Linux, or Windows with OpenCV camera access enabled

## Quick Start

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the project.
4. Run the app.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
repforge
```

## Usage

Run the default webcam:

```bash
python repforge.py
```

Or, after installation:

```bash
repforge
```

Use a different camera index:

```bash
python repforge.py --camera-index 1
```

Adjust pose confidence thresholds:

```bash
python repforge.py --min-detection-confidence 0.6 --min-tracking-confidence 0.6
```

Press `q` to close the window.

## Project Structure

```text
.
├── repforge.py
├── README.md
├── tests/
│   └── test_geometry.py
├── requirements.txt
└── src/
    └── personal_trainer/
        ├── __init__.py
        ├── cli.py
        └── geometry.py
```

## How It Works

The app reads frames from your webcam, detects body landmarks with MediaPipe Pose, calculates the left elbow angle, and increments the push-up counter when the movement transitions from an `up` position to a `down` position.

## Roadmap

- Add support for more exercises
- Improve rep counting accuracy with better motion state handling
- Add tests for angle calculations and movement logic
- Package the app so it can be installed with `pip`

## Troubleshooting

- If the camera does not open, try another `--camera-index` value.
- If macOS blocks webcam access, enable camera permissions for your terminal or IDE.
- If pose detection feels unstable, improve lighting and keep your full upper body visible.

## Development

Run the lightweight test suite with:

```bash
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests are welcome. If you add a feature, keep the setup simple and document any new runtime dependencies.
