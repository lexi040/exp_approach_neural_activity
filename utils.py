import expyriment as xpy
import config
import math
import random

def convert_deg_to_pixels(deg):
    """
    in: degrees between blabla
    out: equivalent of pixels on current monitor
    """
    #how many cm on the screen is 1 degree of a visual angle?
    deg_to_cm = config.VIEWING_DISTANCE_CM * math.tan(math.radians(1))
    #how many pixels per cm does the current screeen have
    cm_to_pixels = config.MONITOR_RESOLUTION_PX[0] / config.MONITOR_SIZE_CM[0]

    return int(round(deg * deg_to_cm *cm_to_pixels))

# def convert_deg_to_pixels(deg):
#     """Convert a visual angle in degrees to pixels on the current screen.

#     Uses Expyriment's conversion, which reads the screen size in pixels itself.
#     Only works after xpy.control.initialize().
#     """
#     px, _ = xpy.misc.geometry.visual_angle_to_position(
#         (deg, deg), config.VIEWING_DISTANCE_CM, config.MONITOR_SIZE_CM)
#     return int(round(px))

def sample_colors(n):
    #take n colors each used max MAX_PER_COLOR times
    pool = list(config.COLOURS) * config.MAX_PER_COLOUR
    return random.sample(pool, n)

def sample_positions(n, side):
    """girl how"""

def make_array(n, side):
    return {"pos": sample_positions(n, side), "col": sample_colors(n)}

def make_array_1SQ_changed(array):
    """
    returns an array with exactly one square changed to a new color from the one passed as an argument
    """
    #copy array
    new =  {"pos": list(array["pos"]), "col": list(array["col"])}
    #randomly pick which squuare to change
    i = random.randrange(len(new["col"]))
    #builds a list of colors the square can change to
    #a color is available if it is not the square's current color and if it has been used less than MAX_PER_COLOR times
    options = [c for c in config.COLOURS
               if c !=new["col"][i] and new["col"].count(c) < config.MAX_PER_COLOUR]
    #randomly pick the new color
    new["col"][i] = random.choice(options)
    return new

def build_canvas(arrays, fixation, screen_size):
    """
    fixes the fixation cross and one or more arrays on a single canvas and renders them simultaneously
    """
    canvas = xpy.stimuli.Canvas(size = screen_size, colour = config.BACKGROUND)
    fixation.plot(canvas)
    side_px = convert_deg_to_pixels(config.SQUARE_SIZE_DEG)
    for arr in arrays:
        for (x,y), name in zip(arr["pos"], arr["col"]):
            xpy.stimuli.Rectangle( size = (side_px, side_px), colour = config.COLOURS[name], position=(convert_deg_to_pixels(x),convert_deg_to_pixels(y))).plot(canvas)

    return canvas

