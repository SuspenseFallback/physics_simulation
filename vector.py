class Vector:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, new_x):
        self._x = new_x

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, new_y):
        self._y = new_y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mult__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __repr__(self):
        return f"Vector (x: {self.x}, y: {self.y})"

    
class Position(Vector):
    def __init__(self, x, y):
        super().__init__(x, y)

    def set_timestep(self, dt):
        self.dt = dt
        return dt

    def link_velocity(self, vel):
        self.vel = vel

    def apply_linked_velocity(self):
        if self.dt is None:
            raise ValueError("No timestep specified")

        if self.vel is None:
            raise ValueError("No linked velocity")

        self.x += self.vel.x * self.dt
        self.y += self.vel.y * self.dt

    def apply_velocity(self, vel):
        if self.dt is None:
            raise ValueError("No timestep specified")

        self.x += vel.x * self.dt
        self.y += (vel.y * self.dt)

    def __repr__(self):
        return f"Position (x: {self.x}, y: {self.y})"
        
class Velocity(Vector):
    def __init__(self, x, y):
        super().__init__(x, y)

    def set_timestep(self, dt):
        self.dt = dt
        return dt

    def link_acceleration(self, accel):
        self.accel = accel

    def apply_linked_acceleration(self):
        if self.dt is None:
            raise ValueError("No timestep specified")

        if self.accel is None:
            raise ValueError("No linked acceleration")

        self.x += (self.accel.x * self.dt)
        self.y += (self.accel.y * self.dt)

    def apply_acceleration(self, accel):
        if self.dt is None:
            raise ValueError("No timestep specified")

        self.x += (accel.x * self.dt)
        self.y += (accel.y * self.dt)

    def __repr__(self):
        return f"Velocity (x: {self.x}, y: {self.y})"
        
class Acceleration(Vector):
    def __init__(self, x, y):
        super().__init__(x, y)

    def __repr__(self):
        return f"Acceleration (x: {self.x}, y: {self.y})"
    
class Gravity(Acceleration):
    def __init__(self, x=0, y=-9.81):
        self.x, self.y = x, y
        super().__init__(x, y)

        self._unlock = False

    @property
    def unlock(self):
        print("Accessed gravity settings")
        return self._unlock

    @unlock.setter
    def unlock(self, lock):
        print("Changed gravity settings")
        self._unlock = lock

    def change_gravity(self, new_x, new_y):
        if self.unlock is False:
            raise ValueError("Gravity not unlocked")

        self.x = new_x
        self.y = new_y

    def __repr__(self):
        return f"Gravity (x: {self.x}, y: {self.y})"