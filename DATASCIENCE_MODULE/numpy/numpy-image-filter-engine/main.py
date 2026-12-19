def display_main_menu():
    """Display the main application menu."""
    print("\n" + "=" * 50)
    print("      NUMPY IMAGE FILTER ENGINE")
    print("=" * 50)
    print("1. Generate New Image")
    print("2. View Image Information")
    print("3. Apply Image Filters")
    print("4. Geometric Transformations")
    print("5. RGB Color Operations")
    print("6. Reset Image")
    print("7. Save Image")
    print("8. View Image Visually")
    print("9. Exit")
    print("=" * 50)


def display_generate_menu():
    """Display the image generation submenu."""
    print("\n--- Generate New Image ---")
    print("1. Black Image")
    print("2. White Image")
    print("3. White Square on Black Background")
    print("4. Horizontal Gradient")
    print("5. Vertical Gradient")
    print("6. Checkerboard")
    print("7. RGB Image")
    print("8. Back to Main Menu")


def get_positive_integer(prompt, default=None):
    """Prompt the user for a positive integer with validation.

    Args:
        prompt (str): The input prompt message.
        default (int, optional): Default value if user presses Enter.

    Returns:
        int: A positive integer entered by the user.
    """
    while True:
        user_input = input(prompt).strip()
        if user_input == "" and default is not None:
            return default
        try:
            value = int(user_input)
            if value <= 0:
                print("Error: Value must be a positive integer.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid integer.")


def get_float_input(prompt, default=None):
    """Prompt the user for a float with validation.

    Args:
        prompt (str): The input prompt message.
        default (float, optional): Default value if user presses Enter.

    Returns:
        float: A float entered by the user.
    """
    while True:
        user_input = input(prompt).strip()
        if user_input == "" and default is not None:
            return default
        try:
            return float(user_input)
        except ValueError:
            print("Error: Please enter a valid number.")


def get_int_input(prompt, default=None):
    """Prompt the user for an integer with validation.

    Args:
        prompt (str): The input prompt message.
        default (int, optional): Default value if user presses Enter.

    Returns:
        int: An integer entered by the user.
    """
    while True:
        user_input = input(prompt).strip()
        if user_input == "" and default is not None:
            return default
        try:
            return int(user_input)
        except ValueError:
            print("Error: Please enter a valid integer.")


def display_filter_menu():
    """Display the image filters submenu."""
    print("\n--- Apply Image Filters ---")
    print("1. Brightness Adjustment")
    print("2. Invert Colors")
    print("3. Black-and-White Thresholding")
    print("4. Contrast Adjustment")
    print("5. Back to Main Menu")


def display_transform_menu():
    """Display the geometric transformations submenu."""
    print("\n--- Geometric Transformations ---")
    print("1. Horizontal Flip")
    print("2. Vertical Flip")
    print("3. Rotate 90°")
    print("4. Rotate 180°")
    print("5. Rotate 270°")
    print("6. Crop")
    print("7. Zoom")
    print("8. Back to Main Menu")


def display_color_menu():
    """Display the RGB color operations submenu."""
    print("\n--- RGB Color Operations ---")
    print("1. Extract Red Channel")
    print("2. Extract Green Channel")
    print("3. Extract Blue Channel")
    print("4. Convert RGB to Grayscale")
    print("5. Back to Main Menu")


def main():
    """Main entry point for the application.

    Runs the main menu loop and coordinates image generation,
    processing, and user interaction.
    """
    current_image = None
    original_image = None

    while True:
        display_main_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            # Generate New Image
            display_generate_menu()
            gen_choice = input("Enter your choice (1-8): ").strip()

            if gen_choice == "8":
                continue

            if gen_choice not in [str(i) for i in range(1, 8)]:
                print("Invalid choice. Returning to main menu.")
                continue

            height = get_positive_integer("Enter image height (default 100): ", default=100)
            width = get_positive_integer("Enter image width (default 100): ", default=100)

            square_size = None
            if gen_choice in ["3", "6"]:
                square_size = get_positive_integer(
                    "Enter square size (default auto): ", default=None
                )

            # Import here to avoid circular imports at this phase
            from image_generator import generate_image

            try:
                current_image = generate_image(
                    int(gen_choice), height, width, square_size
                )
                original_image = current_image.copy()
                print(f"\nImage generated successfully! Shape: {current_image.shape}")
            except Exception as e:
                print(f"Error generating image: {e}")

        elif choice == "2":
            # View Image Information
            if current_image is None:
                print("No image loaded. Please generate an image first.")
            else:
                from image_utils import display_image_info
                display_image_info(current_image)

        elif choice == "3":
            # Apply Image Filters (Phase 2)
            if current_image is None:
                print("No image loaded. Please generate an image first.")
            else:
                display_filter_menu()
                filter_choice = input("Enter your choice (1-5): ").strip()

                if filter_choice == "5":
                    pass
                elif filter_choice not in [str(i) for i in range(1, 5)]:
                    print("Invalid choice. Returning to main menu.")
                else:
                    from filters import apply_filter

                    try:
                        if filter_choice == "1":
                            # Brightness
                            offset = get_int_input(
                                "Enter brightness offset (-255 to 255, default 0): ",
                                default=0,
                            )
                            if not -255 <= offset <= 255:
                                print("Error: Offset must be between -255 and 255.")
                            else:
                                current_image = apply_filter(
                                    current_image, "brightness", offset=offset
                                )
                                print(
                                    f"Brightness adjusted by {offset}."
                                )

                        elif filter_choice == "2":
                            # Invert colors
                            current_image = apply_filter(current_image, "invert")
                            print("Colors inverted.")

                        elif filter_choice == "3":
                            # Thresholding
                            thresh = get_int_input(
                                "Enter threshold value (0-255, default 128): ",
                                default=128,
                            )
                            if not 0 <= thresh <= 255:
                                print("Error: Threshold must be between 0 and 255.")
                            else:
                                current_image = apply_filter(
                                    current_image, "threshold",
                                    threshold_value=thresh
                                )
                                print(f"Threshold applied at {thresh}.")

                        elif filter_choice == "4":
                            # Contrast
                            factor = get_float_input(
                                "Enter contrast factor (>0, default 1.0): ",
                                default=1.0,
                            )
                            if factor <= 0:
                                print("Error: Factor must be greater than 0.")
                            else:
                                current_image = apply_filter(
                                    current_image, "contrast", factor=factor
                                )
                                print(f"Contrast adjusted by factor {factor}.")

                    except Exception as e:
                        print(f"Error applying filter: {e}")

        elif choice == "4":
            # Geometric Transformations (Phase 3)
            if current_image is None:
                print("No image loaded. Please generate an image first.")
            else:
                display_transform_menu()
                transform_choice = input("Enter your choice (1-8): ").strip()

                if transform_choice == "8":
                    pass
                elif transform_choice not in [str(i) for i in range(1, 8)]:
                    print("Invalid choice. Returning to main menu.")
                else:
                    from transformations import apply_transformation

                    try:
                        if transform_choice == "1":
                            # Horizontal Flip
                            current_image = apply_transformation(
                                current_image, "flip_h"
                            )
                            print("Image flipped horizontally.")

                        elif transform_choice == "2":
                            # Vertical Flip
                            current_image = apply_transformation(
                                current_image, "flip_v"
                            )
                            print("Image flipped vertically.")

                        elif transform_choice == "3":
                            # Rotate 90°
                            current_image = apply_transformation(
                                current_image, "rotate_90"
                            )
                            print("Image rotated 90°.")

                        elif transform_choice == "4":
                            # Rotate 180°
                            current_image = apply_transformation(
                                current_image, "rotate_180"
                            )
                            print("Image rotated 180°.")

                        elif transform_choice == "5":
                            # Rotate 270°
                            current_image = apply_transformation(
                                current_image, "rotate_270"
                            )
                            print("Image rotated 270°.")

                        elif transform_choice == "6":
                            # Crop
                            print(f"\nCurrent image size: {current_image.shape[0]} rows x {current_image.shape[1]} columns")
                            top = get_int_input("Enter top row (default 0): ", default=0)
                            left = get_int_input("Enter left column (default 0): ", default=0)
                            bottom = get_int_input(
                                f"Enter bottom row (default {current_image.shape[0]}): ",
                                default=current_image.shape[0],
                            )
                            right = get_int_input(
                                f"Enter right column (default {current_image.shape[1]}): ",
                                default=current_image.shape[1],
                            )
                            current_image = apply_transformation(
                                current_image, "crop",
                                top=top, left=left, bottom=bottom, right=right
                            )
                            print(f"Image cropped to {current_image.shape}.")

                        elif transform_choice == "7":
                            # Zoom
                            scale = get_int_input(
                                "Enter zoom scale factor (>=1, default 2): ",
                                default=2,
                            )
                            if scale < 1:
                                print("Error: Scale factor must be >= 1.")
                            else:
                                current_image = apply_transformation(
                                    current_image, "zoom", scale_factor=scale
                                )
                                print(f"Image zoomed by {scale}x to {current_image.shape}.")

                    except Exception as e:
                        print(f"Error applying transformation: {e}")

        elif choice == "5":
            # RGB Color Operations (Phase 4)
            if current_image is None:
                print("No image loaded. Please generate an image first.")
            else:
                from image_utils import is_grayscale

                if is_grayscale(current_image):
                    print("Error: RGB color operations require an RGB image.")
                    print("Please generate an RGB image first (option 7 in Generate menu).")
                else:
                    display_color_menu()
                    color_choice = input("Enter your choice (1-5): ").strip()

                    if color_choice == "5":
                        pass
                    elif color_choice not in [str(i) for i in range(1, 5)]:
                        print("Invalid choice. Returning to main menu.")
                    else:
                        from color_operations import apply_color_operation

                        try:
                            if color_choice == "1":
                                # Extract Red Channel
                                current_image = apply_color_operation(
                                    current_image, "extract_red"
                                )
                                print("Red channel extracted. Image is now grayscale.")

                            elif color_choice == "2":
                                # Extract Green Channel
                                current_image = apply_color_operation(
                                    current_image, "extract_green"
                                )
                                print("Green channel extracted. Image is now grayscale.")

                            elif color_choice == "3":
                                # Extract Blue Channel
                                current_image = apply_color_operation(
                                    current_image, "extract_blue"
                                )
                                print("Blue channel extracted. Image is now grayscale.")

                            elif color_choice == "4":
                                # Convert RGB to Grayscale
                                current_image = apply_color_operation(
                                    current_image, "rgb_to_grayscale"
                                )
                                print("RGB image converted to grayscale.")

                        except Exception as e:
                            print(f"Error applying color operation: {e}")

        elif choice == "6":
            # Reset Image
            if original_image is None:
                print("No original image to reset to.")
            else:
                current_image = original_image.copy()
                print("Image reset to original.")

        elif choice == "7":
            # Save Image
            if current_image is None:
                print("No image to save.")
            else:
                from image_utils import save_image

                filepath = input("Enter filename to save (e.g., output.png): ").strip()
                if not filepath:
                    print("Error: Filename cannot be empty.")
                else:
                    try:
                        if save_image(current_image, filepath):
                            print(f"Image saved successfully to '{filepath}'.")
                    except ImportError as e:
                        print(f"Error: {e}")
                    except Exception as e:
                        print(f"Error saving image: {e}")

        elif choice == "8":
            # View Image Visually
            if current_image is None:
                print("No image loaded. Please generate an image first.")
            else:
                from image_utils import view_image

                try:
                    view_image(current_image, "Processed Image")
                except ImportError as e:
                    print(f"Error: {e}")
                except Exception as e:
                    print(f"Error viewing image: {e}")

        elif choice == "9":
            print("\nThank you for using NumPy Image Filter Engine. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
