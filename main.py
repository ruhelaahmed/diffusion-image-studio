# main.py

import io
import uuid

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from image2sticker import convert_image_to_sticker


app = FastAPI(

    title="Diffusion Models based App",
    description="Multiple Diffusion Models based app which generates images, stickers, videos and more.",
    version="1.0.0"

)

app.add_middleware(

    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]

)


@app.post("/generate-sticker-from-image")

async def generate_sticker_from_image(image: UploadFile = File(...)):
    """
    Upload an image, get sticker (WebP format) download link.
    """
    # Read image bytes
    image_bytes = await image.read()

    # Convert to sticker
    sticker_bytes = convert_image_to_sticker(image_bytes)

    # Generate unique filename
    filename = f"{uuid.uuid4().hex}_sticker.webp"

    # Return response as download link
    return StreamingResponse(io.BytesIO(sticker_bytes), 
                             media_type="image/webp",
                             headers={
                                 "Content-Disposition": f"attachment; filename={filename}"
                             })

@app.post("/generate-sticker-from-text")

async def generate_sticker_from_text(prompt:str):
    
    """
    Generates a sticker from a user's given text prompt (webp format, specific size).
    """
    