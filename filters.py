import cv2
import numpy as np


def apply_blur(image, ksize):
    if ksize % 2 == 0:
        ksize += 1
    if ksize <= 1:
        return image
    blurred_image = cv2.GaussianBlur(image, (ksize, ksize), 0)
    return blurred_image


def apply_sharpness(image, alpha):
    if alpha == 0:
        return image
    blurry_copy = cv2.GaussianBlur(image, (5, 5), 0)
    sharpened = cv2.addWeighted(image, 1 + alpha, blurry_copy, -alpha, 0)
    return sharpened


def apply_brightness(image, beta):
    if beta == 0:
        return image
    result = cv2.convertScaleAbs(image, alpha=1.0, beta=beta)
    return result


def apply_contrast(image, alpha):
    if alpha == 1.0:
        return image
    result = cv2.convertScaleAbs(image, alpha=alpha, beta=0)
    return result


def apply_edge_detection(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    edges_3channel = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return edges_3channel


def apply_grayscale(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_3channel = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    return gray_3channel


def apply_all_filters(image, blur_val, sharp_val,
                      brightness_val, contrast_val,
                      edge_on, gray_on):
    result = image.copy()

    if gray_on:
        result = apply_grayscale(result)

    if blur_val > 1:
        result = apply_blur(result, blur_val)

    if sharp_val > 0:
        result = apply_sharpness(result, sharp_val)

    if brightness_val != 0:
        result = apply_brightness(result, brightness_val)

    if contrast_val != 1.0:
        result = apply_contrast(result, contrast_val)

    if edge_on:
        result = apply_edge_detection(result)

    return result
