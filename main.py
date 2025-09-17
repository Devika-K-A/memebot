from PIL import Image, ImageDraw, ImageFont

def generate_meme(top_text, bottom_text, template_path="template.jpeg", output_path="meme.jpg"):
    # Load image
    img = Image.open(template_path)
    draw = ImageDraw.Draw(img)

    # Get image size
    W, H = img.size   # <-- define image width and height here

    # Choose a font (adjust path/size if needed)
    font = ImageFont.truetype("arial.ttf", size=40)

    # Add top text (left-aligned at top)
    draw.text((10, 10), top_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    # Measure bottom text size using textbbox
    bbox = draw.textbbox((0, 0), bottom_text, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]

    # Add bottom text (centered near bottom)
    draw.text(((W - w) / 2, H - h - 10), bottom_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    # Save meme
    img.save(output_path)
    print(f"Meme saved as {output_path}")

# Example usage
generate_meme("Hello", "Cutiepie")

