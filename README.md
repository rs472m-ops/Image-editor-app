## Project Overview:

This project is a simple Image Editing Web App built using Python. I created it to understand how image processing works in real-time and how to turn that into a small web application.

The app allows users to upload an image, apply different filters, and download the edited result. While building this, I learned how different libraries work together — especially Streamlit for UI and OpenCV for image processing.

## Project Structure:
The project is organized into separate files so everything is clean and easy to understand:

## app.py:
This is the main file. It runs the Streamlit app and handles user interaction like uploading images and selecting filters.

## filters.py:
This file contains all the image processing functions. Each filter (blur, brightness, etc.) is written here using OpenCV.

## utils.py:
This helps in converting images between different formats (PIL ↔ OpenCV), which is necessary because different libraries use different formats.
## requirements.txt:
his file lists all the libraries required to run the project.

## Filters Implemented:
1. Blur - Smooths the image and reduces noise
2. Sharpness - Enhances edges and fine details
3. Brightness - Adjusts how light or dark the image appears
4. Contrast - Controls the difference between light and dark areas.
5. Edge Detection- Highlights only the outlines in the image.
6. Grayscale - Converts the image to black and white

## App preview

Below Screenshot of the applocation:
![alt text](<$ My image feiter App.png>)

1. DEMO Video:
You can watch the app in action here:[https://drive.google.com/file/d/1tPkp0z29fk-CAxG4sANSiDhuMsV7fgak/view?usp=sharing]


## Technologies Used:

1. Python — main programming language
2. Streamlit — used to build the web interface
3. OpenCV — used for image processing
4. NumPy — used for handling image data as arrays
5. Pillow (PIL) — used for reading and converting images

## What i learned:
1.  How to handle image formats (PIL ↔ OpenCV)
2. How filters work internally using pixel manipulation
3. How to build a simple web app using Streamlit
4. How to structure a project properly


This project helped me understand both the basics of image processing and how to turn code into a usable application.