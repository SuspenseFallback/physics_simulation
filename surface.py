from vector import Position

class Plane:
    def __init__(self, width):
        self.pos = Position(0, 0)
        self.width = width

        self.collides = False
        self.collision_barrier_width = 0.2
        self.cor = 0.8
        self.rev_gravity = False

        self.get_points()

    def get_points(self):
        self.left = [self.pos.x - (self.width/2), self.pos.y]
        self.right = [self.pos.x + (self.width/2), self.pos.y]

        print(self.left, self.right)

    def set_position(self, pos):
        self.pos = pos
        self.get_points()

    def set_collision(self, col):
        self.collides = col

class Line:
    def __init__(self, left, right, rev_gravity=False):
        self.left = left
        self.right = right

        self.collides = True
        self.collision_barrier_width = 0.2
        self.cor = 0.8
        self.rev_gravity = rev_gravity

    def set_collision(self, col):
        self.collides = col
    