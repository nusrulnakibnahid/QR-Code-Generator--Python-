import qrcode
from PIL import Image, ImageDraw, ImageFont

def generate_qr_with_label(data, label, filename):
    # Create QR code
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    # Create new image with space for text
    width, height = qr_img.size
    new_height = height + 60
    final_img = Image.new("RGB", (width, new_height), "white")
    final_img.paste(qr_img, (0, 0))

    # Add text
    draw = ImageDraw.Draw(final_img)

    try:
        font = ImageFont.truetype("arial.ttf", 28)
    except:
        font = ImageFont.load_default()

    text_width = draw.textlength(label, font=font)
    text_x = (width - text_width) / 2
    text_y = height + 15

    draw.text((text_x, text_y), label, fill="black", font=font)

    # Save image
    final_img.save(filename)
    print(f"QR Code saved as: {filename}")

def main():
    print("Labeled QR Code Generator")

    data = input("Enter text or URL: ").strip()
    label = input("Enter QR name (example: Facebook Page): ").strip()

    safe_label = label.replace(" ", "_").lower()
    filename = f"{safe_label}_qr.png"

    generate_qr_with_label(data, label, filename)

if __name__ == "__main__":
    main()
