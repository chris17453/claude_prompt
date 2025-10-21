#!/usr/bin/env python3
"""
OCR script to convert images in the assets directory to markdown files.
"""
import os
from pathlib import Path
from PIL import Image
import pytesseract


def ocr_image_to_markdown(image_path, output_path):
    """
    OCR an image and save the text to a markdown file.

    Args:
        image_path: Path to the input image
        output_path: Path to the output markdown file
    """
    try:
        # Open the image
        img = Image.open(image_path)

        # Perform OCR
        text = pytesseract.image_to_string(img)

        # Just the OCR text, no metadata
        markdown_content = text

        # Write to markdown file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        print(f"✓ Processed: {image_path.name} -> {output_path.name}")
        return True

    except Exception as e:
        print(f"✗ Error processing {image_path.name}: {e}")
        return False


def main():
    """Main function to process all images in the assets directory."""
    # Define directories
    assets_dir = Path("assets")
    converted_dir = Path("converted")

    # Check if assets directory exists
    if not assets_dir.exists():
        print(f"Error: {assets_dir} directory not found!")
        return

    # Create converted directory if it doesn't exist
    converted_dir.mkdir(exist_ok=True)

    # Supported image formats
    image_extensions = {'.png', '.jpg', '.jpeg', '.tiff', '.bmp', '.gif'}

    # Find all image files
    image_files = [
        f for f in assets_dir.iterdir()
        if f.is_file() and f.suffix.lower() in image_extensions
    ]

    if not image_files:
        print(f"No image files found in {assets_dir}")
        return

    print(f"Found {len(image_files)} image(s) to process\n")

    # Process each image
    success_count = 0
    for image_path in sorted(image_files):
        # Create output filename (same name but with .md extension)
        output_filename = image_path.stem + ".md"
        output_path = converted_dir / output_filename

        # Process the image
        if ocr_image_to_markdown(image_path, output_path):
            success_count += 1

    # Summary
    print(f"\n{'='*60}")
    print(f"Processing complete!")
    print(f"Successfully processed: {success_count}/{len(image_files)} images")
    print(f"Output directory: {converted_dir.absolute()}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
