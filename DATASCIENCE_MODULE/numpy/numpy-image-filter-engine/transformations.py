import numpy as np


def flip_horizontal(image):
    """Flip the image horizontally (left-right mirror).

    Uses NumPy slicing with a step of -1 on the column axis (axis 1).
    This reverses the order of columns while keeping rows unchanged.

    Example (3x3):
        Input:  [[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]]
        Output: [[3, 2, 1],
                 [6, 5, 4],
                 [9, 8, 7]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.

    Returns:
        numpy.ndarray: Horizontally flipped image.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    # image[:, ::-1] means: all rows, columns in reverse order
    return image[:, ::-1]


def flip_vertical(image):
    """Flip the image vertically (top-bottom mirror).

    Uses NumPy slicing with a step of -1 on the row axis (axis 0).
    This reverses the order of rows while keeping columns unchanged.

    Example (3x3):
        Input:  [[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]]
        Output: [[7, 8, 9],
                 [4, 5, 6],
                 [1, 2, 3]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.

    Returns:
        numpy.ndarray: Vertically flipped image.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    # image[::-1, :] means: rows in reverse order, all columns
    return image[::-1, :]


def rotate_90(image):
    """Rotate the image 90 degrees counter-clockwise.

    Uses np.rot90() with k=1 (one 90-degree rotation).
    For a 2D array, this transposes and flips rows.

    Example (2x3):
        Input:  [[1, 2, 3],
                 [4, 5, 6]]
        Output: [[3, 6],
                 [2, 5],
                 [1, 4]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.

    Returns:
        numpy.ndarray: Rotated image (shape changes for non-square).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    # np.rot90 rotates counter-clockwise by 90 degrees per k
    return np.rot90(image, k=1)


def rotate_180(image):
    """Rotate the image 180 degrees.

    Uses np.rot90() with k=2 (two 90-degree rotations = 180 degrees).
    Equivalent to flipping both horizontally and vertically.

    Example (2x2):
        Input:  [[1, 2],
                 [3, 4]]
        Output: [[4, 3],
                 [2, 1]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.

    Returns:
        numpy.ndarray: Rotated image (same shape).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    return np.rot90(image, k=2)


def rotate_270(image):
    """Rotate the image 270 degrees counter-clockwise (or 90 degrees clockwise).

    Uses np.rot90() with k=3 (three 90-degree rotations = 270 degrees).

    Example (2x3):
        Input:  [[1, 2, 3],
                 [4, 5, 6]]
        Output: [[4, 1],
                 [5, 2],
                 [6, 3]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.

    Returns:
        numpy.ndarray: Rotated image (shape changes for non-square).
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    return np.rot90(image, k=3)


def crop(image, top, left, bottom, right):
    """Crop the image to a rectangular region.

    Uses NumPy array slicing: image[top:bottom, left:right].
    For RGB images, the third dimension (channels) is preserved automatically.

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.
        top (int): Starting row index (inclusive).
        left (int): Starting column index (inclusive).
        bottom (int): Ending row index (exclusive).
        right (int): Ending column index (exclusive).

    Returns:
        numpy.ndarray: Cropped image region.

    Raises:
        ValueError: If coordinates are invalid or out of bounds.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    height, width = image.shape[0], image.shape[1]

    # Validate coordinates
    if not (0 <= top < bottom <= height):
        raise ValueError(
            f"Invalid row coordinates: 0 <= top({top}) < bottom({bottom}) <= height({height})"
        )
    if not (0 <= left < right <= width):
        raise ValueError(
            f"Invalid column coordinates: 0 <= left({left}) < right({right}) <= width({width})"
        )

    # Slice the image: rows top to bottom, columns left to right
    # For RGB (3D), the channel dimension is included automatically
    return image[top:bottom, left:right]


def zoom(image, scale_factor):
    """Zoom into the image by repeating rows and columns.

    Uses np.repeat() to duplicate each row and column scale_factor times.
    This creates a pixelated zoom effect (nearest-neighbor interpolation).

    Example (2x2, scale_factor=2):
        Input:  [[1, 2],
                 [3, 4]]
        Output: [[1, 1, 2, 2],
                 [1, 1, 2, 2],
                 [3, 3, 4, 4],
                 [3, 3, 4, 4]]

    Args:
        image (numpy.ndarray): Grayscale or RGB image array.
        scale_factor (int): Zoom factor (must be >= 1).

    Returns:
        numpy.ndarray: Zoomed image with dimensions multiplied by scale_factor.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")

    if not isinstance(scale_factor, (int, np.integer)) or scale_factor < 1:
        raise ValueError("scale_factor must be an integer >= 1")

    if scale_factor == 1:
        return image.copy()

    # np.repeat repeats elements along an axis
    # First repeat rows (axis 0), then repeat columns (axis 1)
    # For RGB (3D), repeating axes 0 and 1 preserves the channel axis (axis 2)
    zoomed = np.repeat(image, scale_factor, axis=0)
    zoomed = np.repeat(zoomed, scale_factor, axis=1)

    return zoomed


def apply_transformation(image, transform_type, **kwargs):
    """Apply a named geometric transformation to an image.

    Convenience dispatcher for all transformation operations.

    Args:
        image (numpy.ndarray): Input image array.
        transform_type (str): One of 'flip_h', 'flip_v', 'rotate_90',
                              'rotate_180', 'rotate_270', 'crop', 'zoom'.
        **kwargs: Transformation-specific parameters.

    Returns:
        numpy.ndarray: Transformed image.
    """
    if transform_type == "flip_h":
        return flip_horizontal(image)
    elif transform_type == "flip_v":
        return flip_vertical(image)
    elif transform_type == "rotate_90":
        return rotate_90(image)
    elif transform_type == "rotate_180":
        return rotate_180(image)
    elif transform_type == "rotate_270":
        return rotate_270(image)
    elif transform_type == "crop":
        top = kwargs.get("top", 0)
        left = kwargs.get("left", 0)
        bottom = kwargs.get("bottom", image.shape[0])
        right = kwargs.get("right", image.shape[1])
        return crop(image, top, left, bottom, right)
    elif transform_type == "zoom":
        scale_factor = kwargs.get("scale_factor", 2)
        return zoom(image, scale_factor)
    else:
        raise ValueError(f"Unknown transformation type: {transform_type}")
