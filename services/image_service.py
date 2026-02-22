import os
import base64
from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

BASE_IMAGE_DIR = "generated_images"

LETTER_SCENES = {
    "A": "A colorful apple in a bright children’s book style",
    "B": "A playful beach ball in a sunny playground",
    "C": "A cute white cat sitting on grass",
    "D": "A friendly brown dog in a park",
}

def generate_page_image(
    book_id,
    child_name,
    age,
    letter,
    master_image_path
):

    print("🔥 IMAGE GENERATION STARTED FOR:", letter)

    book_folder = os.path.join(BASE_IMAGE_DIR, str(book_id))
    os.makedirs(book_folder, exist_ok=True)

    output_path = os.path.join(book_folder, f"{letter}.png")

    scene = LETTER_SCENES.get(
        letter,
        f"A bright colorful illustration representing the letter {letter}"
    )

    prompt = f"""
    Semi-realistic children's book illustration.
    High detail. Print ready.
    Alphabet learning theme.
    The focus letter is '{letter}'.
    Scene: {scene}.
    """

    # 🔹 No extra parameters
    response = client.models.generate_images(
        model="imagen-4.0-fast-generate-001",
        prompt=prompt
    )

    # 🔹 Extract first generated image
    image_bytes = base64.b64decode(
        response.generated_images[0].image.image_bytes
    )

    with open(output_path, "wb") as img_file:
        img_file.write(image_bytes)

    print("✅ Image saved:", output_path)

    return output_path