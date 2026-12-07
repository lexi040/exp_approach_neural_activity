import math

EXPERIMENT_NAME = "Vogel & Machizawa (2004) Experiment 1"

BACKGROUND = (128, 128, 128) #grey
FOREGROUND = (0, 0, 0) #black

#timings
CUE_MS = 200
MEMORY_MS = 100
RETENTION_INTERVAL_MS = 900
TEST_ARRAY_MS = 2000 #or less, until the response

#stimulus size and region size, give in DEG so it matches the original paper
SET_SIZE = 4 #number of squares on each side
REGION_WIDTH_DEG = 4
REGION_HEIGHT_DEG = 7.3
REGION_OFFSET_DEG = 3
MIN_DISTANCE_DEG = 2
SQUARE_SIZE_DEG = 0.65


#colours
COLOURS = {
    "red":    (255, 0, 0),
    "blue":   (0, 0, 255),
    "violet": (148, 0, 211),
    "green":  (0, 160, 0),
    "yellow": (255, 255, 0),
    "black":  (0, 0, 0),
    "white":  (255, 255, 255),
}
MAX_PER_COLOUR = 2 #the same colour can appear at most twice in an array

VIEWING_DISTANCE_CM = 57
MONITOR_SIZE_CM = (29.0, 18.8) 
#we can discuss here if we want to have it like this or experyment also has an option
MONITOR_RESOLUTION_PX = (1470, 956)