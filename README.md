# OpenCV Interactive Color Filters

A Python OpenCV project to apply RGB color filters to images.

## Features
-   **RGB Trackbars**: Independently adjust Red, Green, and Blue channels.
-   **Sample Image**: Auto-generates a test image if none is provided.
-   **Save**: Export your filtered images.

## Installation

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. Use Sample Image
Run without arguments to use the built-in colorful pattern:
```bash
python main.py
```

### 2. Use Your Own Image
Provide the path to an image file:
```bash
python main.py path/to/your/image.jpg
```

### Controls
-   **Sliders**: Adjust Red, Green, Blue intensity (0% to 200%).
-   **'r'**: Reset to original (100%).
-   **'s'**: Save image.
-   **'q'**: Quit.
