import base64, json
from pathlib import Path
import requests
from uuid import uuid4

from .config import (IMAGES_DIR, 
                     IMAGE_MODEL, 
                     CLOUDFLARE_ACCOUNT_ID, 
                     CLOUDFLARE_API_TOKEN )


def generate_image(prompt: str) -> Path | None:
    """    
        If no Gemini API key is configured, this function returns None.
        The project still works as a RAG + scene-reconstruction system.
    """

    if not CLOUDFLARE_ACCOUNT_ID or not CLOUDFLARE_API_TOKEN:
        raise RuntimeError("Clodudfare credentials are missing") # A runtime error is an error that happens while a program is actively running, after it has already passed syntax or compilation checks

    
    #Configure cloudfare 
    url = f"https://api.cloudflare.com/client/v4/accounts/{CLOUDFLARE_ACCOUNT_ID}/ai/run/{IMAGE_MODEL}"
    headers = {"Authorization": f"Bearer {CLOUDFLARE_API_TOKEN}"}
    payload = {
    "prompt": prompt,
    "steps": 4,   # 1-8, default 4
    }

    response = requests.post(url, headers=headers, json=payload, timeout=120)
    print("Status code:", response.status_code)
    print("Response body:", response.text[:1000])
    response.raise_for_status() # checks whether an HTTP request succeeded or failed, usually client (400-499) & server (500-599) errors
    data = response.json()

    if not data.get("success"):
        raise RuntimeError(data.get("errors"))

    image_b64 = data["result"]["image"]
    image = base64.b64decode(image_b64) #decodes from 
    output_path = IMAGES_DIR/f"{uuid4()}.jpg"
    

    with open(output_path, "wb") as f:
        f.write(image)

    return output_path