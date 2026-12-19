# 2D Image Filter Engine Using Pure NumPy

A CLI-based image-processing application that generates synthetic images and applies image-processing operations using NumPy.

All image-processing operations are performed with NumPy arrays. Pillow is used only for saving image files (not for processing).

## Project Structure

```
numpy-image-filter-engine/
├── main.py                      # CLI menu & user interaction
├── image_generator.py           # Synthetic image generation
├── image_utils.py               # Image validation, info, save/load utilities
├── filters.py                   # Image filters (brightness, invert, threshold, contrast)
├── transformations.py           # Geometric transformations (flip, rotate, crop, zoom)
├── color_operations.py          # RGB color operations (channels, grayscale)
├── requirements.txt             # Dependencies
└── README.md                    # Documentation
```

## Getting Started

### Prerequisites

- Python 3.x
- NumPy
- Pillow (for saving images)
- Matplotlib (for viewing images visually)

### Installation

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
cd numpy-image-filter-engine
python main.py
```

## Features

### 1. Generate New Image
- Black Image
- White Image
- White Square on Black Background
- Horizontal Gradient
- Vertical Gradient
- Checkerboard
- RGB Image

### 2. View Image Information
Displays shape, dimensions, data type, min/max pixel values, and image type (grayscale/RGB).

### 3. Apply Image Filters
- Brightness Adjustment (with offset)
- Invert Colors
- Black-and-White Thresholding
- Contrast Adjustment (with factor)

### 4. Geometric Transformations
- Horizontal Flip
- Vertical Flip
- Rotate 90°, 180°, 270°
- Crop (with coordinate validation)
- Zoom (with scale factor)

### 5. RGB Color Operations
- Extract Red Channel
- Extract Green Channel
- Extract Blue Channel
- Convert RGB to Grayscale

### 6. Reset Image
Restores the original generated image.

### 7. Save Image
Saves the processed image to PNG, JPG, BMP, or TIFF using Pillow.

### 8. View Image Visually
Displays the current image in a window using matplotlib. Grayscale images
are shown with a colormap; RGB images are shown in full color. Includes a
colorbar showing pixel value range.

### 9. Exit
Exits the application gracefully.

## File Responsibilities

| File | Responsibility |
|------|----------------|
| `main.py` | CLI menu, user input, coordinates all modules |
| `image_generator.py` | Creates synthetic images as NumPy arrays |
| `image_utils.py` | Validates arrays, displays info, saves images |
| `filters.py` | Brightness, invert, threshold, contrast |
| `transformations.py` | Flip, rotate, crop, zoom |
| `color_operations.py` | Channel extraction, RGB→grayscale |

## NumPy Concepts Practiced

- **Array creation**: `np.zeros`, `np.full`, `np.linspace`
- **Array tiling**: `np.tile` for gradients
- **Coordinate grids**: `np.indices` for checkerboard
- **Array slicing**: `[::-1]` for flips, `[top:bottom, left:right]` for crop
- **Broadcasting**: Scalar operations applied to entire arrays
- **`np.clip()`**: Prevent overflow/underflow to 0–255 range
- **`np.where()`**: Boolean masking for thresholding
- **`np.rot90()`**: 90-degree rotations
- **`np.repeat()`**: Nearest-neighbor zoom
- **Channel indexing**: `[:, :, 0]` for RGB channel extraction
- **Weighted sum**: `np.sum(array * weights, axis=2)` for grayscale
- **`np.stack()`**: Combine channels into RGB
- **`np.copy()`**: Deep copy for reset functionality
- **`dtype=np.uint8`**: Image pixel type

## Example Usage

```python
from image_generator import generate_image
from filters import apply_filter
from transformations import apply_transformation
from color_operations import apply_color_operation
from image_utils import save_image

# Generate an image
img = generate_image(4, 100, 100)  # Horizontal gradient

# Apply brightness
img = apply_filter(img, 'brightness', offset=50)

# Flip horizontally
img = apply_transformation(img, 'flip_h')

# Save
save_image(img, 'output.png')
```

## Data Types

- All images use `uint8` dtype (pixel values 0–255)
- Grayscale: shape `(height, width)`
- RGB: shape `(height, width, 3)`
