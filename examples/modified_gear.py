from mechanism import SpurGear
import matplotlib.pyplot as plt

# Modified gear parameters
gear = SpurGear(N=80, pd=32, agma=True, size=500)

# Generate gear profile
fig, ax = gear.plot()

# Add custom title
ax.set_title("Modified Spur Gear - 80 Teeth")

# Save graph
fig.savefig("modified_gear.png", dpi=300)

# Display graph
plt.show()

# Display gear properties
gear.rundown()