import numpy as np


def validate_image(image):
    """Validate that the input is a proper NumPy image array.

    Checks:
        - Input is a NumPy ndarray
        - Array is 2D (grayscale) or 3D with 3 channels (RGB)
        - Array is not empty

    Args:
        image: The object to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    if not isinstance(image, np.ndarray):
        return False

    if image.size == 0:
        return False

    if image.ndim == 2:
        return True  # Grayscale image

    if image.ndim == 3 and image.shape[2] == 3:
        return True  # RGB image

    return False


def is_grayscale(image):
    """Check whether the image is grayscale (2D array).

    Args:
        image (numpy.ndarray): The image array.

    Returns:
        bool: True if grayscale, False if RGB.
    """
    return image.ndim == 2


def is_rgb(image):
    """Check whether the image is RGB (3D array with 3 channels).

    Args:
        image (numpy.ndarray): The image array.

    Returns:
        bool: True if RGB, False if grayscale.
    """
    return image.ndim == 3 and image.shape[2] == 3


def display_image_info(image):
    """Print detailed information about the image array.

    Displays shape, dimensions, data type, min/max pixel values,
    and whether the image is grayscale or RGB.

    Args:
        image (numpy.ndarray): The image array to inspect.
    """
    if not validate_image(image):
        print("Invalid image array.")
        return

    print("\n--- Image Information ---")
    print(f"Shape        : {image.shape}")
    print(f"Dimensions   : {image.ndim}")
    print(f"Data type    : {image.dtype}")
    print(f"Min pixel    : {image.min()}")
    print(f"Max pixel    : {image.max()}")
    print(f"Image type   : {'Grayscale' if is_grayscale(image) else 'RGB'}")
    print("-------------------------\n")


def get_original_copy(image):
    """Return a copy of the original image for reset functionality.

    Uses np.copy() to create a deep copy so modifications to the
    processed image do not affect the original.

    Args:
        image (numpy.ndarray): The original image array.

    Returns:
        numpy.ndarray: A copy of the original image.
    """
    return np.copy(image)


def save_image(image, filepath):
    """Save the image array to a file using Pillow.

    Pillow is used only for file I/O (writing the image file),
    not for any image-processing operations. All processing is
    done with NumPy arrays.

    Supports grayscale (2D) and RGB (3D) uint8 arrays.

    Args:
        image (numpy.ndarray): The image array to save (uint8).
        filepath (str): Path to the output file (e.g., 'output.png').

    Returns:
        bool: True if saved successfully, False otherwise.

    Raises:
        TypeError: If image is not a NumPy array.
        ValueError: If image is invalid or filepath has unsupported extension.
        ImportError: If Pillow is not installed.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not validate_image(image):
        raise ValueError("Invalid image array for saving.")

    if not filepath or not filepath.strip():
        raise ValueError("filepath cannot be empty.")

    filepath = filepath.strip()

    # Check supported extension
    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff')
    if not filepath.lower().endswith(valid_extensions):
        raise ValueError(
            f"Unsupported file extension. Use one of: {valid_extensions}"
        )

    try:
        from PIL import Image

        # Pillow expects uint8 arrays
        # For grayscale (2D), use mode 'L'; for RGB (3D), use mode 'RGB'
        if image.ndim == 2:
            pil_image = Image.fromarray(image, mode='L')
        else:
            pil_image = Image.fromarray(image, mode='RGB')

        pil_image.save(filepath)
        return True

    except ImportError:
        raise ImportError(
            "Pillow is required to save images. Install it with: pip install Pillow"
        )
    except Exception as e:
        raise IOError(f"Failed to save image: {e}")


def view_image(image, title="Image"):
    """Display a NumPy image array visually using matplotlib.

    Shows grayscale images with a colormap and RGB images in full color.
    Includes a colorbar for pixel value reference.

    Args:
        image (numpy.ndarray): The image array to display (grayscale 2D or RGB 3D).
        title (str): Title for the plot window.

    Raises:
        TypeError: If image is not a NumPy array.
        ValueError: If image is invalid.
        ImportError: If matplotlib is not installed.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not validate_image(image):
        raise ValueError("Invalid image array for viewing.")

    try:
        import matplotlib.pyplot as plt

        plt.figure(figsize=(6, 6))
        if is_grayscale(image):
            plt.imshow(image, cmap='gray', vmin=0, vmax=255)
        else:
            plt.imshow(image)

        plt.title(title)
        plt.axis('off')
        plt.colorbar(label='Pixel Value')
        plt.show()

    except ImportError:
        raise ImportError(
            "matplotlib is required to view images visually. "
            "Install it with: pip install matplotlib"
        )

