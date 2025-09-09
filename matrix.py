from PIL import Image
import numpy as np

originalImage = Image.open("./Tiger.jpg")
originalRaster = originalImage.load()

finalImage = Image.new("RGB", (originalImage.width, originalImage.height))
finalRaster = finalImage.load()

matrix = np.array([[1, 0, 0],
                   [0, -1, originalImage.height-1],
                   [0, 0, 1]])

for x in range(originalImage.width):
    for y in range(originalImage.height):
        pixel = originalRaster[x,y]
        
        vector = np.array([x,y,1])
        
        result = matrix @ vector
        
        xp = result[0]
        yp = result[1]
        
        finalRaster[xp, yp] = pixel
        
finalImage.save("./vertical_flip.png")