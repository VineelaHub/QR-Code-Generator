"""
QR Code Generator

This accepts a URL from the user and generates a QR code image.
The generated QR code is saved as a PNG file in the same project folder.
"""

from pathlib import Path
from urllib.parse import urlparse

import qrcode


OUTPUT_FILE = "qr_code.png"


def is_valid_url(url: str) -> bool:
    """Validate that the entered value looks like a complete URL."""
    parsed_url = urlparse(url)
    return parsed_url.scheme in ("http", "https") and bool(parsed_url.netloc)


def generate_qr_code(url: str, output_file: str = OUTPUT_FILE) -> Path:
    """
    Generate a QR code for the given URL and save it as a PNG file.

    Args:
        url: The website URL to encode in the QR code.
        output_file: Name of the PNG file to create.

    Returns:
        Path to the generated QR code image.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    qr_image = qr.make_image(fill_color="black", back_color="white")
    output_path = Path(output_file)
    qr_image.save(output_path)

    return output_path


def main() -> None:
    print("QR Code Generator")
    print("--------------------------------")

    url = input("Enter a complete URL: ").strip()

    if not is_valid_url(url):
        print("Invalid URL. Please enter a URL that starts with http:// or https://")
        return

    output_path = generate_qr_code(url)
    print(f"QR code generated successfully: {output_path.resolve()}")


if __name__ == "__main__":
    main()
