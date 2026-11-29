import numpy as np

def crop(img, top, bottom, left, right):
    '''
    Cut out a rectangle from an image
    
    Keeps rows top:bottom and columns left:right, with all channels.
    Like Python slicing, `bottom` and `right` are excluded, so the
    result has shape (bottom - top, right - left, channels).

    Returns a copy, so changing the result never changes `img`.
    '''

    return img[top:bottom, left:right, :].copy()


def flip_v(img):
    '''
    Flip an image upside down (mirror top <-> bottom).

    Reverses the order of the rows (axis 0); columns and channels
    stay the same. Output has the same shape as `img`.

    Returns a copy, so changing the result never changes 'img'
    '''
    return img[::-1, :, :].copy()

def flip_h(img):
    '''
    Mirror an image left <-> right.

    Reverses the order of the columns (axis 1) in every row; rows and
    channels stay the same. Output has the same shape as `img`.

    Returns a copy, so changing the result never changes `img`.
    '''
    return img[:, ::-1, :].copy()

def red_only(img):
    '''
    Keep only the red channel of an image.

    Sets green and blue (channels 1 and 2) to 0 for every pixel; red
    stays unchanged. Output has the same shape and dtype as `img`, and
    the image looks red-tinted.

    Always returns a copy: this function writes values, so it works on
    a copy to make sure `img` is never modified.
    '''
    out = img.copy()
    out[:, :, (1, 2)] = 0
    return out[:, :, :]