from PIL import Image 
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


class Conv:
  def __init__(self, image, kernel, padding = False):
    self.image = image
    self.kernel = kernel
    self.image_result = None
    self.padding = padding
    

  def convolve(self):
     image = self.image.convert("L")
     img = np.array(image, dtype= np.int32)

     x, y = self.kernel.shape
     if(x!=y):
       raise ValueError("Kernel must be square")
     
     if(self.padding==True):
       if(x%2 !=0):
         img = np.pad(img, pad_width = x//2, mode = "constant", constant_values = 0)
       else:
         total = x - 1
         before = total//2
         after = total - before
         img = np.pad(img, ((before, after), (before, after)), mode = "constant", constant_values = 0)
         
         
       

     windows = sliding_window_view(img, (x,y))
     result = (self.kernel*windows).sum(axis=(2,3))
     self.image_result = Image.fromarray(np.clip(result, 0, 255).astype(np.uint8))
    
  def view(self):
    if self.image_result is None:
      print("Convolve first")
      return
    self.image_result.show()
    



im = Image.open("test_image.ppm")

kernel1= np.array([[1,0],[0,-1]])
kernel2 = np.array([[1,1],[1,-1]])


conv1 = Conv(im, kernel1,True)
conv1.convolve()
conv1.view()
conv2 = Conv(im, kernel2,True)
conv2.convolve()
conv2.view()



