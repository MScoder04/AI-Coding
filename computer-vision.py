import cv2


# Load the image

image = cv2.imread('flowers1.jpg')


# Resize the window to a specific size without resizing the image

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)  # Create a resizable window

cv2.resizeWindow('Loaded Image', 800, 500)  # Set the window size to 800x500 pixels (width x height)


# Display the image in the resized window

cv2.imshow('Loaded Image', image)


# Convert the image to grayscale

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image, (224, 224))
cv2.imshow('Preprocessed Image', resized_image)

cv2.waitKey(0)  # Wait for a key press

cv2.destroyAllWindows()  # Close the window


# Print image properties

print(f"Image Dimensions: {image.shape}")  # Height, Width, Channels