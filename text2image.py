# # Generates image from user given text prompt

# # Necessary imports
# import os
# from dotenv import load_dotenv
# import google.generativeai as genai

# # Load environment variables from .env file
# load_dotenv()
# gemini_api_key = os.getenv("GEMINI_API_KEY")

# # Initialize the Gemini API Client
# genai.configure(

#     api_key = gemini_api_key,
    
# )

# model = genai.GenerativeModel(

#     model_name = "gemini-2.0-flash-preview-image-generation",
# )


# def build_prompt(user_text_prompt: str) -> str:
    
#     """
#     Builds a clean and optimized prompt for Gemini image generation,
#     filtering out terms like 'sticker' and enhancing for visual quality.
#     """
    
#     import re

#     # Normalize and remove common sticker-related phrases (case insensitive)
#     cleaned_prompt = re.sub(r'\bsticker(s)?\b|\bsticker of\b', '', user_text_prompt, flags=re.IGNORECASE).strip()

#     # Enhance prompt with clear, LLM-friendly guidance
#     enhanced_prompt = f"""Generate a photorealistic, high-quality image based on the following description:
    
#     "{cleaned_prompt}"

#     The image should be visually compelling, with attention to detail, texture, color, and lighting. 
#     Ignore any sticker-style formatting or emoji-style rendering. Use natural composition and realistic proportions.
#     """

#     return enhanced_prompt.strip()


# def generate_image_from_text(prompt: str) -> bytes:
#     """
#     Generates an image from a text prompt using Gemini API.
    
#     Args:
#         prompt (str): The text prompt for image generation.
        
#     Returns:
#         bytes: The generated image in bytes format.
#     """
    
#     # Build the prompt
#     final_prompt = build_prompt(prompt)
    
#     # Generate the image
#     response = genai.generate_image(
#         prompt=final_prompt,
#         size="1024x1024",  # Specify the desired size
#         style="photorealistic"  # Ensure the style is photorealistic
#     )
    
#     # Return the image bytes
#     return response.image_bytes

# generate_image_from_text("An astronaut riding a horse in a futuristic cityscape at sunset")


import requests
from PIL import Image
from io import BytesIO

API_URL = "https://api-inference.huggingface.co/models/black-forest-labs/FLUX.1-dev"
headers = {
    "Authorization": "Bearer YOUR_HUGGINGFACE_TOKEN"
}

payload = {
    "inputs": "high rise building destroyed by a missile"
}

response = requests.post(API_URL, headers=headers, json=payload)

print(response.status_code)
print(response.headers.get("Content-Type"))
print(response.content[:500])


# Save or display the image
image = Image.open(BytesIO(response.content))
image.save("output.png")
image.show()

PIL.Image.Image.save("output.png")

