from PIL import Image
import numpy as np

def load_image(path):
    img = Image.open(path).convert("RGB")
    img = img.resize((200, 200))

    pixels = np.array(img)
    pixels = pixels.reshape(-1, 3)

    return pixels