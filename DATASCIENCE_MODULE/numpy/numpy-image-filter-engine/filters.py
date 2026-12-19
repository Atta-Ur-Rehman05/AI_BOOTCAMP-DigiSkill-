import numpy as np


def _to_float(image):
    """Convert image array to float for safe arithmetic.

    NumPy uint8 arrays overflow/underflow during addition/subtraction.
    Converting to float64 prevents this, then we clip and convert back.

    Args:
        image (numpy.ndarray): Input image array (uint8).

    Returns:
        numpy.ndarray: Float64 copy of the image.
    """
    return image.astype(np.float64)


def _to_uint8(image):
    """Clip values to [0, 255] and convert back to uint8.

    Args:
        image (numpy.ndarray): Float image array.

    Returns:
        numpy.ndarray: Clipped uint8 image array.
    """
    return np.clip(image, 0, 255).astype(np.uint8)


def adjust_brightness(image, offset):
    """Adjust brightness by adding a constant offset to every pixel.

    Positive offset brightens; negative offset darkens.
    Uses broadcasting: the offset is added to every element simultaneously.

    Example:
        Input  (3x3): [[10, 50, 100],
                       [150, 200, 250],
                       [0, 30, 60]]
        Offset: +40
        Output: [[50, 90, 140],
                 [190, 240, 255],
                 [40, 70, 100]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array (uint8).
        offset (int): Brightness offset (can be negative).

    Returns:
        numpy.ndarray: Brightness-adjusted image (uint8).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    float_img = _to_float(image)
    float_img = float_img + offset  # Broadcasting: scalar added to every pixel
    return _to_uint8(float_img)


def invert_colors(image):
    """Invert colors by subtracting each pixel from 255.

    Uses arithmetic operation on the entire array via broadcasting.
    Black becomes white, white becomes black.

    Example:
        Input  (3x3): [[0, 100, 255],
                       [50, 150, 200]]
        Output: [[255, 155, 0],
                 [205, 105, 55]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array (uint8).

    Returns:
        numpy.ndarray: Color-inverted image (uint8).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    float_img = _to_float(image)
    inverted = 255.0 - float_img  # Broadcasting: 255 minus every pixel
    return _to_uint8(inverted)


def threshold(image, threshold_value=128):
    """Apply black-and-white thresholding.

    Pixels >= threshold become 255 (white).
    Pixels < threshold become 0 (black).
    Uses np.where() with boolean masking.

    Example:
        Input  (3x3): [[50, 150, 200],
                       [10, 100, 255]]
        Threshold: 128
        Output: [[0, 255, 255],
                 [0, 0, 255]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array (uint8).
        threshold_value (int): Threshold between 0 and 255 (default 128).

    Returns:
        numpy.ndarray: Thresholded binary image (uint8).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not 0 <= threshold_value <= 255:
        raise ValueError("threshold_value must be between 0 and 255")

    # np.where(condition, x, y): where condition True -> x, else y
    # Boolean mask: image >= threshold_value
    result = np.where(image >= threshold_value, 255, 0)
    return result.astype(np.uint8)


def adjust_contrast(image, factor):
    """Adjust contrast by stretching pixel values around the midpoint (127.5).

    Formula: new_pixel = 127.5 + (pixel - 127.5) * factor
    - factor > 1: increases contrast (stretches away from midpoint)
    - factor < 1: decreases contrast (compresses toward midpoint)
    - factor = 1: no change

    Uses broadcasting for the arithmetic operations.

    Example:
        Input  (3x3): [[0, 128, 255]]
        Factor: 2.0
        Midpoint: 127.5
        Output: [[0, 128, 255]] (0→0, 128→128.5→128, 255→255)

    Args:
        image (numpy.ndarray): Grayscale or RGB image array (uint8).
        factor (float): Contrast factor (must be > 0).

    Returns:
        numpy.ndarray: Contrast-adjusted image (uint8).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if factor <= 0:
        raise ValueError("contrast factor must be greater than 0")

    float_img = _to_float(image)
    midpoint = 127.5
    # Stretch around midpoint: midpoint + (pixel - midpoint) * factor
    adjusted = midpoint + (float_img - midpoint) * factor
    return _to_uint8(adjusted)


def apply_filter(image, filter_type, **kwargs):
    """Apply a named filter to an image.

    Convenience dispatcher for all filter operations.

    Args:
        image (numpy.ndarray): Input image array.
        filter_type (str): One of 'brightness', 'invert', 'threshold', 'contrast'.
        **kwargs: Filter-specific parameters.

    Returns:
        numpy.ndarray: Filtered image (uint8).
    """
    if filter_type == "brightness":
        offset = kwargs.get("offset", 0)
        return adjust_brightness(image, offset)
    elif filter_type == "invert":
        return invert_colors(image)
    elif filter_type == "threshold":
        threshold_value = kwargs.get("threshold_value", 128)
        return threshold(image, threshold_value)
    elif filter_type == "contrast":
        factor = kwargs.get("factor", 1.0)
        return adjust_contrast(image, factor)
    else:
        raise ValueError(f"Unknown filter type: {filter_type}")
