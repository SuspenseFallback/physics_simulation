from simulation import Simulation
from objects import Object
from surface import Plane, Line
from vector import Position
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches

TIMESTEP = 0.001

sim = Simulation()
sim.set_timestep(TIMESTEP)

obj = Object()
pos = Position(5, 20)
obj.set_position(pos)
obj.set_gravity(sim.gravity)


floor = Plane(30)
floor.set_position(Position(0, 0))

sim.add_object(obj)
sim.add_surface(floor)
sim.run_simulation()

# Drawing

fig, ax = plt.subplots()
ax.set_xlim(-10, 20)
ax.set_ylim(0, 20)

circles = []
for obj in sim.objects:
    x, y = obj.pos.x, obj.pos.y
    c = patches.Circle((x, y), radius=0.2, color="red")
    ax.add_patch(c)
    circles.append(c)

lines = []
for obj in sim.surfaces:
    print(obj.left[0], obj.right[0], obj.left[1], obj.right[1])

    if obj.rev_gravity:
        color = "pink"
    else:
        color="black"

    line = ax.plot(
        [obj.left[0], obj.right[0]],  # x coordinates
        [obj.left[1], obj.right[1]],  # y coordinates
        color=color,
        linewidth=2
    )

def animate(frame):
    sim.run_timestep() 
    for circle, obj in zip(circles, sim.objects):
        x, y = obj.pos.x, obj.pos.y
        circle.center = (x, y) 
    return circles

ani = animation.FuncAnimation(fig, animate, frames=200, interval=TIMESTEP * 1000, blit=True)
plt.xlim(-20, 30)
plt.ylim(-20, 50)
plt.show()