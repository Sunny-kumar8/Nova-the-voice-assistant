import asyncio
import os
from random import randint
from PIL import Image
import requests
from dotenv import load_dotenv, get_key
from time import sleep

load_dotenv()

API_KEY = get_key('.env', 'HuggingFaceAPIKey')
API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

FOLDER = "Data"
os.makedirs(FOLDER, exist_ok=True)

async def fetch_image(session_prompt):
    payload = {
        "inputs": session_prompt,
        "options": {"wait_for_model": True}
    }
    response = await asyncio.to_thread(requests.post, API_URL, headers=HEADERS, json=payload)
    if response.status_code == 200 and "image" in response.headers.get("content-type", ""):
        return response.content
    else:
        print(f"Error from API: {response.status_code} {response.text}")
        return None

async def generate_images(prompt: str, count=4):
    tasks = []
    for i in range(count):
        seed = randint(0, 1000000)
        full_prompt = f"{prompt}, quality=4k, sharpness=maximum, ultra high details, high resolution, seed={seed}"
        tasks.append(fetch_image(full_prompt))
    results = await asyncio.gather(*tasks)
    return results

def save_and_open_images(prompt, images):
    for i, img_bytes in enumerate(images, start=1):
        if img_bytes:
            filename = f"{prompt.replace(' ', '_').lower()}{i}.jpg"
            path = os.path.join(FOLDER, filename)
            with open(path, "wb") as f:
                f.write(img_bytes)
            try:
                img = Image.open(path)
                img.show()
                sleep(1)
            except Exception as e:
                print(f"Failed to open {path}: {e}")
        else:
            print(f"Image {i} not generated due to error.")

def read_prompt_from_file(filepath):
    try:
        with open(filepath, "r") as f:
            data = f.read().strip()
            if ',' in data:
                prompt, status = data.split(",", 1)
                return prompt.strip(), status.strip()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
    return None, None

def write_status_to_file(filepath, status="False,False"):
    try:
        with open(filepath, "w") as f:
            f.write(status)
    except Exception as e:
        print(f"Error writing to {filepath}: {e}")

def main_loop():
    file_path = r"Frontend\Files\ImageGeneration.data"  # adjust path as needed
    while True:
        prompt, status = read_prompt_from_file(file_path)
        if prompt and status == "True":
            print(f"Generating images for prompt: {prompt}")
            images = asyncio.run(generate_images(prompt))
            save_and_open_images(prompt, images)
            write_status_to_file(file_path, "False,False")
            break
        else:
            sleep(1)

if __name__ == "__main__":
    main_loop()
