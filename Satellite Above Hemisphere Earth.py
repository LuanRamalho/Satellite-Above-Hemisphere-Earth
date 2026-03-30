import pyvista as pv
import numpy as np

# Cria uma esfera com raio 1
sphere = pv.Sphere(radius=1)

# Gera ruído aleatório baseado no número de pontos da esfera
noise = np.random.rand(sphere.n_points)
sphere["elevation"] = noise

# Configura o visualizador (plotter)
plotter = pv.Plotter()
plotter.add_mesh(sphere, scalars="elevation", cmap="terrain")

# Exibe o resultado
plotter.show()