import pygame

class TimingBar:
    """Timing bar mechanic for Blacksmith Timing Game."""
    def __init__(self, x, y, width, height, marker_width=10, sweet_spot_width=40):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.marker_width = marker_width
        self.marker_pos = x
        self.direction = 1  # 1 for right, -1 for left
        self.speed = 0.2  # Slower speed for smoother timing
        self.sweet_spot_x = x + (width - sweet_spot_width) // 2
        self.sweet_spot_width = sweet_spot_width

    def update(self):
        self.marker_pos += self.direction * self.speed
        if self.marker_pos <= self.x:
            self.marker_pos = self.x
            self.direction = 1
        elif self.marker_pos >= self.x + self.width - self.marker_width:
            self.marker_pos = self.x + self.width - self.marker_width
            self.direction = -1

    def draw(self, surface):
        pygame.draw.rect(surface, (200, 200, 200), (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, (0, 255, 0), (self.sweet_spot_x, self.y, self.sweet_spot_width, self.height))
        pygame.draw.rect(surface, (255, 0, 0), (int(self.marker_pos), self.y, self.marker_width, self.height))

    def get_accuracy(self):
        marker_center = self.marker_pos + self.marker_width / 2
        sweet_center = self.sweet_spot_x + self.sweet_spot_width / 2
        distance = abs(marker_center - sweet_center)
        return distance
