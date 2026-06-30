from PIL import Image 
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


class Conv:
  def __init__(self, image, kernel):
    self.image = image
    self.kernel = kernel

  def convolve(self):
     image = self.image.convert("L")
     img = np.array(image, dtype= np.int32)
     x, y = self.kernel.shape

     windows = sliding_window_view(img, (x,y))
     result = (self.kernel*windows).sum(axis=(2,3))
     image_result = Image.fromarray(np.clip(result, 0, 255).astype(np.uint8))
     image_result.show()



      

      
      
      
    

im = Image.open("test_image.ppm")

kernel1= np.array([[1,0],[0,-1]])
kernel2 = np.array([[1,1],[1,-1]])


conv1 = Conv(im, kernel1)
conv1.convolve()
conv2 = Conv(im, kernel2)
conv2.convolve()

















# im = Image.open("test_image.ppm")


# im = im.convert("L")
# img = np.array(im,dtype=np.int32)

# windows = sliding_window_view(img, (2,2))

# conv = np.array([[1,0],[0,-1]])
# result = ((conv*windows).sum(axis=(2,3)))
# Image.fromarray(np.clip(result, 0, 255).astype(np.uint8)).show()

