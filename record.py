import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame
from PIL import Image
import numpy
import imageio.v2 as imageio

def capture(grid, frames, prerun=0, padding=0):

    surface = pygame.Surface((grid.width + (2*padding), grid.height +(2*padding)))

    for _ in range(prerun):
        grid.update()

    images = []
    for _ in range(frames):
        grid.update()
        surface.fill((0,0,0))
        grid.draw(surface, padding)
        pixelarray = pygame.surfarray.array3d(surface)
        images.append(Image.fromarray(pixelarray.swapaxes(0, 1)))

    return images

def savevideo(images, path, fps):
    with imageio.get_writer(path, mode='I', fps=fps, quality=8) as writer:
        for image in images:
            writer.append_data(numpy.asarray(image))
