import cv2
import numpy as np
from PIL import Image


def pil_to_cv2(pil_image):
    if pil_image.mode == 'RGBA':
        pil_image = pil_image.convert('RGB')
    rgb_array = np.array(pil_image)
    bgr_array = cv2.cvtColor(rgb_array, cv2.COLOR_RGB2BGR)
    return bgr_array


def cv2_to_pil(cv2_image):
    rgb_array = cv2.cvtColor(cv2_image, cv2.COLOR_BGR2RGB)
    pil_image = Image.fromarray(rgb_array)
    return pil_image


def cv2_to_bytes(cv2_image):
    success, buffer = cv2.imencode('.png', cv2_image)
    image_bytes = buffer.tobytes()
    return image_bytes