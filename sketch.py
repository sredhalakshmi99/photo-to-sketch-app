import cv2

# Read image
image = cv2.imread("photo.png")

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Invert image
inverted_image = 255 - gray_image

# Blur image
blurred = cv2.GaussianBlur(inverted_image, (21, 21), 0)

# Invert blurred image
inverted_blur = 255 - blurred

# Create pencil sketch
sketch = cv2.divide(gray_image, inverted_blur, scale=256.0)

# Save output
cv2.imwrite("sketch.png", sketch)

print("Sketch created successfully!")
