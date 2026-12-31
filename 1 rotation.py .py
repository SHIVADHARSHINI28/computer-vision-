import cv2

# Read the input image
img = cv2.imread("/Users/divya.k/sample.jpg")

if img is not None:

    # Rotate image
    rotate90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    rotate180 = cv2.rotate(img, cv2.ROTATE_180)
    rotate270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Rotation", rotate90)
    cv2.imshow("180 Degree Rotation", rotate180)
    cv2.imshow("270 Degree Rotation", rotate270)

    # Save images
    cv2.imwrite("90.jpg", rotate90)
    cv2.imwrite("180.jpg", rotate180)
    cv2.imwrite("270.jpg", rotate270)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("Image not found!")
