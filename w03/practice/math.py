import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

#create data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x,y)
Z = X**2 + Y**2

#create 3D plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection = '3d')

# Create the 3D surface plot and store it in the 'surf' variable
surf = ax.plot_surface(X, Y, Z, cmap='viridis')

#Add labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

ax.set_title('Z = x**2 + y**2 (3D Surface)')
#Add color bar
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=20)
plt.tight_layout()
plt.show()

'''
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

#create data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x,y)
Z = X**2 + Y**2

#create 3D plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection = '3d')

#Add labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

ax.set_title('Z = x**2 + y**2 (3D Surface)')
#Add color bar
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=20)
plt.tight_layout()
plt.show()
'''
'''
how codes should be written
1. import numpy as np
2. import matplotlib.pyplot as plt
3. from mpl_toolkits.mplot3d import Axes3D
defining the grid
  eg  x= np.linspace(arg1, arg2, number_of_points)
      y= np.linspace(arg1, arg2, number_of_points)
define mesh
X,Y = np.meshgrid(x,y)
Z = np.sin( X + Y)

#create 3D plot
fig = plot.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection = '3d')

#Add labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

ax.set_title('Z = x**2 + y**2 (3D Surface)')
#Add color bar
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=20)
plt.tight_layout()
plt.show()

'''

