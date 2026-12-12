import cv2

image = cv2.imread('ice.jpg')


if image is None:
    print("image not found!")
else:
    print(image.shape)

cv2.namedWindow('loaded image', cv2.WINDOW_NORMAL)

cv2.resizeWindow('loaded image' , 800 , 500)

cv2.imshow('loaded image', image)

cv2.waitKey(0)

cv2.destroyAllWindows()


print(f"Image Dimensions: {image.shape}")