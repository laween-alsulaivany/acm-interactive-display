"""
Game Configuration
"""

# Display Settings
FULLSCREEN = True
TARGET_FPS = 60
WINDOW_TITLE = "ACM Interactive Display - Quibbles' Journey"

# Grid Settings
GRID_WIDTH = 10 # Number of columns
GRID_HEIGHT = 7 # Number of rows
CELL_SIZE = 120 # Size of each cell in pixels

# Difficulty Settings

# speed: base speed of obstacles
# multiplier: speed increase per lane
# obstacles_per_lane: number of obstacles in each lane
# pedestrians: number of pedestrians in the game

DIFFICULTY_EASY = {
    "speed": 1.5,
    "multiplier": 1.1,
    "obstacles_per_lane": 2,
    "pedestrians": 1
}

DIFFICULTY_MEDIUM = {
    "speed": 2.0,
    "multiplier": 1.2,
    "obstacles_per_lane": 3,
    "pedestrians": 2
}

DIFFICULTY_HARD = {
    "speed": 3,
    "multiplier": 1.4,
    "obstacles_per_lane": 4,
    "pedestrians": 3
}

# Active Difficulty
DIFFICULTY = DIFFICULTY_HARD

# Game Settings
PLAYER_START_ROW = 0
GOAL_ROW = 6
BIKE_LANE = 1
GRASS_LANE = 2
STREET_LANES = [3, 4, 5]
OBSTACLES_PER_LANE = DIFFICULTY["obstacles_per_lane"]
PEDESTRIANS_COUNT = DIFFICULTY["pedestrians"]

# Movement
MOVE_COOLDOWN = 0.15 # Seconds (prevents double-taps)

# Collision
COLLISION_TOLERANCE = 0.9 # More is harder (0.5 = half size, 1.0 = full size)

# Death messages (context-aware funny messages)
DEATH_MESSAGES_BIKE = [
    "Bike lane violation!",
    "Quibbles got doored!",
    "Should've worn a helmet!",
    "Two wheels, one penguin, zero luck!",
    "Bike bell rang too late!",
    "Cycled straight into trouble!",
]

DEATH_MESSAGES_CAR = [
    "Look both ways, Quibbles!",
    "Campus traffic jam!",
    "That's gonna leave a mark!",
    "Dragon Express... to the hospital!",
    "Fender bender with a penguin!",
    "Should've taken the bus!",
]

DEATH_MESSAGES_MOWER = [
    "Grass isn't the only thing getting cut!",
    "Lawn mower wins this round!",
    "Quibbles got trimmed!",
    "MSUM maintenance: 1, Quibbles: 0",
    "Fresh-cut penguin!",
    "The grass looked greener... literally!",
]

DEATH_MESSAGES_PEDESTRIAN = [
    "Student collision detected!",
    "Pedestrian right of way!",
    "Late for class AND hit Quibbles!",
    "Coffee spill casualty!",
    "Textbook knockout!",
    "Wrong side of the sidewalk!",
]

DEATH_MESSAGE_DURATION = 1.25 # Seconds

# Speed Settings
BASE_OBSTACLE_SPEED = DIFFICULTY["speed"]
SPEED_MULTIPLIER = DIFFICULTY["multiplier"]

# Colors
MAROON = (122, 0, 25)
WHITE = (255, 255, 255)
GRAY = (90, 90, 90)
BLACK = (0, 0, 0)
DARK_GRAY = (40, 40, 40) # For grid lines

# Accent colors
BIKE_COLOR = (200, 50, 50)
COFFEE_COLOR = (139, 90, 43)
STUDENT_COLOR = (70, 130, 180)
BOOK_COLOR = (85, 107, 47)

# UI Colors
BG_COLOR = BLACK
GRID_LINE_COLOR = DARK_GRAY
SAFE_ZONE_COLOR = (20, 50, 20)
GOAL_ZONE_COLOR = (50, 30, 20)
SHOW_GRID_LINES = False # Toggle grid lines

# Text
FONT_SIZE_LARGE = 48
FONT_SIZE_MEDIUM = 32
FONT_SIZE_SMALL = 24
WIN_MESSAGE = "Quibbles reached the bus stop safely!"
WIN_DISPLAY_TIME = 3.0  # Seconds

# Input
MODE_SWITCH_HOLD_TIME = 2.0  # Seconds to hold for mode switch

# Obstacle types
OBSTACLE_TYPES = {
    "BIKE": {"name": "BIKE", "color": BIKE_COLOR},
    "CAR": {"name": "CAR", "color": STUDENT_COLOR},
    "MOWER": {"name": "MOWER", "color": BOOK_COLOR},
    "PEDESTRIAN": {"name": "PEDESTRIAN", "color": STUDENT_COLOR},
}
