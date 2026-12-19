import numpy as np


def create_black_image(height, width):
    """Create a black grayscale image (all pixels = 0).

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8,
                       filled with zeros (black).
    """
    return np.zeros((height, width), dtype=np.uint8)


def create_white_image(height, width):
    """Create a white grayscale image (all pixels = 255).

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8,
                       filled with 255 (white).
    """
    return np.full((height, width), 255, dtype=np.uint8)


def create_white_square_on_black(height, width, square_size=None):
    """Create a black image with a white square centered in the middle.

    Uses array slicing to place a white square region on a black background.

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.
        square_size (int, optional): Size of the square side. Defaults to
                                     min(height, width) // 4.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8.
    """
    if square_size is None:
        square_size = min(height, width) // 4

    image = np.zeros((height, width), dtype=np.uint8)

    # Calculate top-left corner to center the square
    start_y = (height - square_size) // 2
    start_x = (width - square_size) // 2

    # Use slicing to set the square region to white (255)
    image[start_y:start_y + square_size, start_x:start_x + square_size] = 255

    return image


def create_horizontal_gradient(height, width):
    """Create a grayscale horizontal gradient from black (left) to white (right).

    Uses np.linspace to generate evenly spaced values from 0 to 255 across
    the width, then tiles them across rows.

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8.
    """
    # Create a 1D gradient from 0 to 255 across the width
    gradient = np.linspace(0, 255, width, dtype=np.uint8)

    # Tile the gradient across all rows using broadcasting
    # gradient[np.newaxis, :] has shape (1, width); broadcasting makes it (height, width)
    image = np.tile(gradient, (height, 1))

    return image


def create_vertical_gradient(height, width):
    """Create a grayscale vertical gradient from black (top) to white (bottom).

    Uses np.linspace to generate evenly spaced values from 0 to 255 across
    the height, then tiles them across columns.

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8.
    """
    # Create a 1D gradient from 0 to 255 across the height
    gradient = np.linspace(0, 255, height, dtype=np.uint8)

    # Reshape to (height, 1) and tile across columns using broadcasting
    image = np.tile(gradient[:, np.newaxis], (1, width))

    return image


def create_checkerboard(height, width, square_size=10):
    """Create a checkerboard pattern using alternating black and white squares.

    Uses np.indices to create coordinate grids, then integer division and
    modulo to determine which cells should be black or white.

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.
        square_size (int): Size of each checkerboard square in pixels.

    Returns:
        numpy.ndarray: A 2D array of shape (height, width) with dtype uint8.
    """
    # Create coordinate grids for rows and columns
    rows, cols = np.indices((height, width))

    # Integer division gives the "block" index for each pixel
    # Adding row and col block indices, then modulo 2 gives alternating pattern
    checker = ((rows // square_size) + (cols // square_size)) % 2

    # Convert 0/1 pattern to 0/255 (black/white)
    image = checker * 255
    image = image.astype(np.uint8)

    return image


def create_rgb_image(height, width):
    """Create a synthetic RGB image with distinct color regions.

    Creates an image with three vertical color bands:
    - Left third: Red channel dominant
    - Middle third: Green channel dominant
    - Right third: Blue channel dominant

    Uses NumPy array slicing on a 3D array of shape (height, width, 3).

    Args:
        height (int): Image height in pixels.
        width (int): Image width in pixels.

    Returns:
        numpy.ndarray: A 3D array of shape (height, width, 3) with dtype uint8.
    """
    # Create a 3D array: (height, width, 3) for R, G, B channels
    image = np.zeros((height, width, 3), dtype=np.uint8)

    third = width // 3

    # Left third: Red channel = 255
    image[:, 0:third, 0] = 255

    # Middle third: Green channel = 255
    image[:, third:2 * third, 1] = 255

    # Right third: Blue channel = 255
    image[:, 2 * third:, 2] = 255

    return image


def generate_image(choice, height=100, width=100, square_size=None):
    """Generate a synthetic image based on user choice.

    Args:
        choice (int): The image type to generate (1-7).
        height (int): Image height.
        width (int): Image width.
        square_size (int): Size for checkerboard or white square.

    Returns:
        numpy.ndarray: The generated image array.
    """
    if choice == 1:
        return create_black_image(height, width)
    elif choice == 2:
        return create_white_image(height, width)
    elif choice == 3:
        return create_white_square_on_black(height, width, square_size)
    elif choice == 4:
        return create_horizontal_gradient(height, width)
    elif choice == 5:
        return create_vertical_gradient(height, width)
    elif choice == 6:
        return create_checkerboard(height, width, square_size if square_size is not None else 10)
    elif choice == 7:
        return create_rgb_image(height, width)
    else:
        raise ValueError(f"Invalid image choice: {choice}")
