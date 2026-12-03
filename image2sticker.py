# Converts given image to a sticker to use on whatsapp 

import os
import io
from PIL import Image
from rembg import remove

def convert_image_to_sticker(image_bytes: bytes) -> bytes:
    
    """
    Converts an image to a sticker format by 
    1. Removing the background
    2. Resizing the image to 512 x 512 pixels
    3. Saving the image in webp format
    4. Making sure its size in KBs remain less than 100 KB
    
    """
    # Remove background
    output_data = remove(image_bytes)
    image = Image.open(io.BytesIO(output_data)).convert("RGBA")

    # Resize image to 512x512 pixels
    target_size = (512, 512)
    image.thumbnail(target_size, Image.LANCZOS)

    # Center the image on transparent canvas
    canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
    x = (target_size[0] - image.width) //2
    y = (target_size[1] - image.height) //2
    canvas.paste(image, (x, y), mask=image)

    # Save the image in-memory buffer with size limit
    quality = 90
    output_buffer = io.BytesIO()
    canvas.save(output_buffer, format="WEBP", lossless=False, quality=quality, method=6)

    # Compress under 100 KB
    while output_buffer.tell() > 100 * 1024 and quality > 30:
        quality -=5
        output_buffer = io.BytesIO()
        canvas.save(output_buffer, format="WEBP", lossless=False, quality=quality, method=6)

    return output_buffer.getvalue()