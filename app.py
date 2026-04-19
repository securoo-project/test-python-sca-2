import numpy as np
from PIL import Image


def process_image(path):
    img = Image.open(path)
    return np.array(img)
