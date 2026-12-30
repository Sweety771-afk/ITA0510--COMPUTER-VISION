import cv2
import numpy as np

# Read image using NumPy
path = r"C:\Users\Bhava\OneDrive\ドキュメント\ComputerVision_Lab\cv image.jpg"

img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)

# Check image
if img is None:
    print("Error: Unable to read image!")
else:
    # Convert to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
