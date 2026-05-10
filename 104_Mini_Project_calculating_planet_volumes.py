

import numpy as np

radii = np.array([2439.7, 6051.8, 6371, 69911, 58232, 25362, 24622])

r = 10
volume = 4/3 * np.pi * r**3   # r**3 is cubing a number
print(volume)

volumes = 4/3 * np.pi * radii**3   # r**3 is cubing a number
print(volumes)

radiii = np.random.randint(1, 1000, 1000000)

volumes = 4/3 * np.pi * radiii**3   # r**3 is cubing a number
print(volumes)