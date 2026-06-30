from PIL import Image 
import numpy as np

im = Image.open("test_image.ppm")


im = im.convert("L")
print(im.format, im.size, im.mode)

# 1200 * 1600 pixels 

width, height = im.size

im2 = Image.new("L", (width - 1, height - 1))
conv = np.array([[0,0],[1,0]])

for y in range(height - 1):
    for x in range(width - 1):
        s = (
            conv[0][0]*im.getpixel((x, y))
            + conv[0][1] * im.getpixel((x, y + 1))
            + conv[1][0] * im.getpixel((x + 1, y))
            + conv[1][1] * im.getpixel((x + 1, y + 1))
        )

        s = max(0, min(255, int(s)))
        im2.putpixel((x, y), s)

im2.show()






