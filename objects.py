from vector import Position, Velocity, Acceleration, Gravity

class Object:
    def __init__(self):
        print("Initialising object")
        self.pos = None
        self.vel = None
        self.accel = None
        self.dt = None
        
        self.initialize_forces()

    def initialize_forces(self):
        self.pos = Position(0, 0)
        self.vel = Velocity(0, 0)
        self.accel = Acceleration(0, 0)

        self.pos.link_velocity(self.vel)
        self.vel.link_acceleration(self.accel)

    def set_position(self, new_pos):
        self.pos = new_pos
        self.pos.set_timestep(self.dt)
        self.pos.link_velocity(self.vel)

    def set_velocity(self, new_vel):
        self.vel = new_vel
        self.vel.set_timestep(self.dt)
        self.pos.link_velocity(self.vel)
        self.vel.link_acceleration(self.accel)

    def set_accel(self, new_accel):
        self.accel = new_accel
        self.vel.link_acceleration(new_accel)

    def set_gravity(self, gravity):
        print("Set acceleration of object to gravity")
        self.set_accel(gravity)

    def set_timestep(self, dt):
        self.dt = dt

        self.pos.set_timestep(dt)
        self.vel.set_timestep(dt)
    
    def update_log(self):
        pass
        # print(f"Object's new position is ({self.pos.x}, {self.pos.y})")
        # print(f"Object's new velocity is ({self.vel.x}, {self.vel.y})")

    def apply_forces(self):
        # print("Applying forces on object")
        self.vel.apply_linked_acceleration()
        self.pos.apply_linked_velocity()
        self.update_log()