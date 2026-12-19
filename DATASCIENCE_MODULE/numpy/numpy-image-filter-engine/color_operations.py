import numpy as np


def extract_red_channel(image):
    """Extract the red channel from an RGB image.

    Uses channel indexing on the third axis: image[:, :, 0] selects
    all rows, all columns, and only the first channel (red).
    Returns a 2D grayscale array representing red intensity.

    Example (2x2 RGB):
        Input[:, :, 0] = [[10, 20],
                          [30, 40]]
        Output = [[10, 20],
                  [30, 40]]

    Args:
        image (numpy.ndarray): RGB image array of shape (height, width, 3).

    Returns:
        numpy.ndarray: Red channel as 2D array of shape (height, width).

    Raises:
        ValueError: If image is not RGB (3D with 3 channels).
        TypeError: If input is not a NumPy array.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not (image.ndim == 3 and image.shape[2] == 3):
        raise ValueError(
            "extract_red_channel requires an RGB image "
            f"(shape HxWx3), got shape {image.shape}"
        )

    # image[:, :, 0] = all rows, all columns, channel index 0 (red)
    return image[:, :, 0].copy()


def extract_green_channel(image):
    """Extract the green channel from an RGB image.

    Uses channel indexing: image[:, :, 1] selects the second channel.

    Args:
        image (numpy.ndarray): RGB image array of shape (height, width, 3).

    Returns:
        numpy.ndarray: Green channel as 2D array of shape (height, width).

    Raises:
        ValueError: If image is not RGB.
        TypeError: If input is not a NumPy array.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not (image.ndim == 3 and image.shape[2] == 3):
        raise ValueError(
            "extract_green_channel requires an RGB image "
            f"(shape HxWx3), got shape {image.shape}"
        )

    # image[:, :, 1] = all rows, all columns, channel index 1 (green)
    return image[:, :, 1].copy()


def extract_blue_channel(image):
    """Extract the blue channel from an RGB image.

    Uses channel indexing: image[:, :, 2] selects the third channel.

    Args:
        image (numpy.ndarray): RGB image array of shape (height, width, 3).

    Returns:
        numpy.ndarray: Blue channel as 2D array of shape (height, width).

    Raises:
        ValueError: If image is not RGB.
        TypeError: If input is not a NumPy array.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not (image.ndim == 3 and image.shape[2] == 3):
        raise ValueError(
            "extract_blue_channel requires an RGB image "
            f"(shape HxWx3), got shape {image.shape}"
        )

    # image[:, :, 2] = all rows, all columns, channel index 2 (blue)
    return image[:, :, 2].copy()


def rgb_to_grayscale(image):
    """Convert an RGB image to grayscale using standard luminance weights.

    Uses the ITU-R BT.601 luma coefficients:
        gray = 0.299 * R + 0.587 * G + 0.114 * B

    This reflects human perception: green appears brightest, red middle,
    blue darkest. Uses element-wise multiplication and summation across
    the channel axis (axis=2).

    Example (1x3 RGB):
        Input[:, :, :] = [[[100, 50, 25]]]
        gray = 0.299*100 + 0.587*50 + 0.114*25
             = 29.9 + 29.35 + 2.85
             = 62.1 -> 62 (uint8)

    Args:
        image (numpy.ndarray): RGB image array of shape (height, width, 3).

    Returns:
        numpy.ndarray: Grayscale image of shape (height, width), dtype uint8.

    Raises:
        ValueError: If image is not RGB.
        TypeError: If input is not a NumPy array.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not (image.ndim == 3 and image.shape[2] == 3):
        raise ValueError(
            "rgb_to_grayscale requires an RGB image "
            f"(shape HxWx3), got shape {image.shape}"
        )

    # Standard grayscale weights (ITU-R BT.601)
    weights = np.array([0.299, 0.587, 0.114], dtype=np.float64)

    # Convert to float for weighted arithmetic (avoid uint8 overflow)
    float_img = image.astype(np.float64)

    # Weighted sum across channel axis (axis=2)
    # Result shape: (height, width)
    gray = np.sum(float_img * weights, axis=2)

    # Clip to valid range and convert back to uint8
    gray = np.clip(gray, 0, 255).astype(np.uint8)

    return gray


def create_rgb_from_channels(red, green, blue):
    """Create an RGB image from three separate 2D channel arrays.

    Uses np.stack() to combine three (H, W) arrays into a single
    (H, W, 3) array along a new third axis.

    Args:
        red (numpy.ndarray): 2D array for red channel.
        green (numpy.ndarray): 2D array for green channel.
        blue (numpy.ndarray): 2D array for blue channel.

    Returns:
        numpy.ndarray: RGB image of shape (height, width, 3), dtype uint8.

    Raises:
        ValueError: If channel arrays don't have matching shapes.
        TypeError: If inputs are not NumPy arrays.
    """
    for name, channel in [("red", red), ("green", green), ("blue", blue)]:
        if not isinstance(channel, np.ndarray):
            raise TypeError(f"{name} channel must be a NumPy array")

    if red.shape != green.shape or red.shape != blue.shape:
        raise ValueError(
            f"Channel shapes must match: red={red.shape}, "
            f"green={green.shape}, blue={blue.shape}"
        )

    # np.stack along axis=2 creates (H, W, 3) from three (H, W) arrays
    rgb = np.stack([red, green, blue], axis=2)

    # Ensure uint8
    return rgb.astype(np.uint8)


def apply_color_operation(image, operation, **kwargs):
    """Apply a named color operation to an image.

    Convenience dispatcher for all color operations.

    Args:
        image (numpy.ndarray): Input image array.
        operation (str): One of 'extract_red', 'extract_green',
                         'extract_blue', 'rgb_to_grayscale',
                         'create_rgb_from_channels'.
        **kwargs: Operation-specific parameters.

    Returns:
        numpy.ndarray: Result of the color operation.
    """
    if operation == "extract_red":
        return extract_red_channel(image)
    elif operation == "extract_green":
        return extract_green_channel(image)
    elif operation == "extract_blue":
        return extract_blue_channel(image)
    elif operation == "rgb_to_grayscale":
        return rgb_to_grayscale(image)
    elif operation == "create_rgb_from_channels":
        red = kwargs.get("red")
        green = kwargs.get("green")
        blue = kwargs.get("blue")
        if red is None or green is None or blue is None:
            raise ValueError(
                "create_rgb_from_channels requires red, green, and blue"
            )
        return create_rgb_from_channels(red, green, blue)
    else:
        raise ValueError(f"Unknown color operation: {operation}")
