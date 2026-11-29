import numpy as np
import matplotlib.pyplot as plt

img = plt.imread("../images/input/photo.jpg").copy()

def crop(img, top, bottom, left, right):
    '''
    Cut out a rectangle from an image
    
    Keeps rows top:bottom and columns left:right, with all channels.
    Like Python slicing, `bottom` and `right` are excluded, so the
    result has shape (bottom - top, right - left, channels).

    Returns a copy, so changing the result never changes `img`.
    '''

    return img[top:bottom, left:right, :].copy()
