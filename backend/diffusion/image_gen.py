import requests


def generate_image(prompt):
    try:
        # Encode prompt for URL
        url = f"https://image.pollinations.ai/prompt/{prompt.replace(' ', '%20')}"

        response = requests.get(url)

        if response.status_code == 200:
            image_path = "output.png"
            with open(image_path, "wb") as f:
                f.write(response.content)
            return image_path

        return "Image generation failed"

    except Exception as e:
        return f"Image generation failed: {str(e)}"