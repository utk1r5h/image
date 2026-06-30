from PIL import Image 
import numpy as np

im = Image.open("test_image.ppm")


im = im.convert("L")
img = np.array(im)
print(im.format, im.size, im.mode)

# 1200 * 1600 pixels 

width, height = im.size

im2 = Image.new("L", (width - 1, height - 1))
conv = np.array([[1,0],[0,-1]])

for y in range(height - 1):
    for x in range(width - 1):
        patch = img[y:y+2, x:x+2]
        s = (conv*patch).sum()
        
        s = max(0, min(255, int(s)))
        im2.putpixel((x, y), s)

im2.show()






