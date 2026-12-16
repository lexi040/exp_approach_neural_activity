import math

EXPERIMENT_NAME = "Vogel & Machizawa (2004) Experiment 1"

BACKGROUND = (128, 128, 128) #grey
FOREGROUND = (0, 0, 0) #black

#timings
CUE_ARROW_MS = 200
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

#trial vallues
SOA_MIN_MS = 300          #arrow onset to memory array onset (cue)
SOA_MAX_MS = 400
FIX_BETWEEN_TRIALS_MS = 1000 #we can modify this one on how we think it's the best
ARROW_OFFSET_DEG = 1 #how far above the cross is the arrow, we can also modify it
#for the keys I wasn't sure which one is the best, but f and j usually have a bump on the keyboard which makes it easier to place fingers
SAME_KEY_NAME = "f"
DIFFERENT_KEY_NAME = "j"


SIDES = ["left", "right"]
TRIAL_TYPES = ["same", "different"]
TRIALS_PER_CONDITION = 2   # 2 x 4 conditions = 8 trials while testing; raise later

HINT_OFFSET_DEG = 4.5   # response reminder below the cross, just under the square regions (our choice)


#practice trials before the real ones (saved with block = "practice", left out of the analysis)
PRACTICE_TRIALS = 4
#break screen every N trials; 4 while testing so we can see it, raise later (e.g. 50)
BREAK_EVERY = 4