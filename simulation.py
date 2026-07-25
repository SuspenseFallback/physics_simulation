from vector import Gravity, Velocity
import numpy as np

class Simulation:
    def __init__(self):
        print("Initialising simulation")
        self.gravity = Gravity()

        self.objects = []
        self.surfaces = []

        self.dt = 0.01
        self.num_steps = 100
        
    def set_gravity(self, grav):
        self.gravity = grav
        for obj in self.objects:
            obj.set_gravity(self.gravity)


    def reverse_gravity(self):
        new_gravity = Gravity(-self.gravity.x, -self.gravity.y)
        self.gravity = new_gravity

        print(new_gravity)

        for obj in self.objects:
            obj.set_gravity(self.gravity)

    def add_object(self, obj):
        obj.set_timestep(self.dt)
        obj.set_gravity(self.gravity)
        self.objects.append(obj)

    def add_surface(self, surface):
        self.surfaces.append(surface)

    def _update_objects_timestep(self, new):
        for obj in self.objects:
            obj.set_timestep(new)

    def set_timestep(self, new):
        self.dt = new
        self._update_objects_timestep(new)

    def collide(self, obj, surface):
        dx = surface.right[0] - surface.left[0]
        dy = surface.right[1] - surface.left[1]
        normal = [-dy, dx]  # perpendicular vector
        # normalize
        length = (normal[0]**2 + normal[1]**2)**0.5
        normal = [normal[0]/length, normal[1]/length]

        print(normal)

        v = [obj.vel.x, obj.vel.y]
        v_dot_n = v[0]*normal[0] + v[1]*normal[1]  # velocity along normal
        v_normal = [v_dot_n*normal[0], v_dot_n*normal[1]]
        v_tangent = [v[0]-v_normal[0], v[1]-v_normal[1]]

        e = surface.cor
        v_normal = [-e * v_normal[0], -e * v_normal[1]]
        obj.set_velocity(Velocity(v_tangent[0] + v_normal[0], v_tangent[1] + v_normal[1]))


    def check_collisions(self, obj):
        for surface in self.surfaces:
            if not surface.collides:
                continue
            
            left = np.array(surface.left)
            right = np.array(surface.right)

            x_lerp = np.linspace(left[0], right[0], 100)
            y_lerp = np.linspace(left[1], right[1], 100)

            for x, y in np.column_stack((x_lerp, y_lerp)):
                if (x - surface.collision_barrier_width) <= (obj.pos.x)  <= (x + surface.collision_barrier_width) and (y - surface.collision_barrier_width) <= obj.pos.y  <= (y + surface.collision_barrier_width):
                    self.collide(obj, surface)

                    print(surface.rev_gravity)

                    if surface.rev_gravity:
                        print("Reverse")
                        self.reverse_gravity()

                    break

    

    def run_timestep(self):
        for obj in self.objects:
            obj.apply_forces()
            self.check_collisions(obj)

    def run_simulation(self):
        print("Starting simulation")
        for i in range(self.num_steps):
            self.run_timestep()

        print("Ending simulation")
