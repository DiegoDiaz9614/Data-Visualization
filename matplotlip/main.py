import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 100)
y = x * 2
z = x ** 2

# Exercise 1
fig = plt.figure()
ax = fig.add_axes([0, 0, 1, 1])
ax.plot(x, y, color='blue', lw=2)
ax.set_xlabel('X Label')
ax.set_ylabel('Y Label')
ax.set_title('Exercise 1 Plot')
plt.show()

# Exercise 2
fig = plt.figure()
ax1 = fig.add_axes([0, 0, 1, 1])
ax2 = fig.add_axes([0.2, 0.5, 0.2, 0.2])
ax1.plot(x, y, color='red')
ax2.plot(x, y, color='green')
plt.show()

# Exercise 3
fig = plt.figure()
ax1 = fig.add_axes([0, 0, 1, 1])
ax2 = fig.add_axes([0.2, 0.5, 0.4, 0.4])
ax1.plot(x, y, lw=2)
ax2.plot(x, z, lw=2, color='orange')
ax2.set_xlim([20, 22])
ax2.set_ylim([30, 50])
plt.show()

# Exercise 4
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))
axes[0].plot(x, y, 'b--', lw=2)
axes[0].set_title('X vs Y')
axes[1].plot(x, z, 'r', lw=3)
axes[1].set_title('X vs Z')
plt.tight_layout()
plt.show()
