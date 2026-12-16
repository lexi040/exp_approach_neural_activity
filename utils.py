import expyriment as xpy
import config
import math
import random
import csv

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
    """Return n random square centres (x, y) in degrees inside one region.
    The whole square stays inside the 4 x 7.3 deg region, and square centres
    on the same side are at least MIN_DISTANCE_DEG apart (Methods)"""

    #-3 if left and 3 if right, Expyriment puts (0, 0) at the screen centre
    centre_x = -config.REGION_OFFSET_DEG if side == "left" else config.REGION_OFFSET_DEG
    #to define the possible region of the squares
    # Furthest a square's centre may be from the region centre so the whole
    # square stays inside the region: half the region minus half a square
    max_x = (config.REGION_WIDTH_DEG - config.SQUARE_SIZE_DEG) / 2
    max_y = (config.REGION_HEIGHT_DEG - config.SQUARE_SIZE_DEG) / 2

    for attempt in range(1000):
        positions = []
        for draw in range(200):
            x = centre_x + random.uniform(-max_x, max_x)
            y = random.uniform(-max_y, max_y)
            if all(math.hypot(x - old_x, y - old_y) >= config.MIN_DISTANCE_DEG
                   for old_x, old_y in positions):
                positions.append((x, y))
            if len(positions) == n:
                return positions
    raise RuntimeError("Could not place the squares")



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
    return new, i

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

def build_cue(side, fixation, screen_size):
    """Creats the canvas with the fixation cross and arrow cue, depedning if the condiition is left or right"""
    arrow = xpy.stimuli.TextLine(
        text="←" if side == "left" else "→",
        text_size=80,
        position=(0, convert_deg_to_pixels(config.ARROW_OFFSET_DEG))
    )

    canvas = xpy.stimuli.Canvas(
        size=screen_size,
        colour=config.BACKGROUND
    )

    fixation.plot(canvas)
    arrow.plot(canvas)

    return canvas

def run_trial(exp, fixation, responses, set_size, cued_side, trial_type):   
    """Run one trial and return the response ('same'/'different') and RT in ms."""
    # Build everything before the timed part
    soa = random.randint(config.SOA_MIN_MS, config.SOA_MAX_MS)

    cue_canvas = build_cue(cued_side, fixation, exp.screen.size)
    cue_canvas.preload()
        # set_size squares on EACH side (both sides always have the same number)
    memory_arrays = {"left": make_array(set_size, "left"),
                     "right": make_array(set_size, "right")}
    test_arrays = dict(memory_arrays)
    changed_index = None
    if trial_type == "different":
        test_arrays[cued_side], changed_index = make_array_1SQ_changed(memory_arrays[cued_side])

    memory_canvas = build_canvas([memory_arrays["left"], memory_arrays["right"]], fixation, exp.screen.size)
    memory_canvas.preload()
    test_canvas = build_canvas([test_arrays["left"], test_arrays["right"]], fixation, exp.screen.size)
        # Response reminder on the test screen
    response_hint = xpy.stimuli.TextLine(
        text=f"[{config.SAME_KEY_NAME.upper()}] Same     [{config.DIFFERENT_KEY_NAME.upper()}] Different",
        text_size=20,
        position=(0, -convert_deg_to_pixels(config.HINT_OFFSET_DEG))
    )
    response_hint.plot(test_canvas)
    test_canvas.preload()

    # Timed sequence (Fig. 1a)
    # present() returns how many ms it took to draw the screen.
    # We subtract that from each wait, so every screen stays up for its
    # intended time in total instead of (drawing time + intended time).
    t = fixation.present()
    exp.clock.wait(config.FIX_BETWEEN_TRIALS_MS - t)

    t = cue_canvas.present()
    exp.clock.wait(config.CUE_ARROW_MS - t)

    t = fixation.present()
    exp.clock.wait(soa - config.CUE_ARROW_MS - t)   # arrow onset -> memory array onset = soa

    t = memory_canvas.present()
    exp.clock.wait(config.MEMORY_MS - t)

    t = fixation.present()
    exp.clock.wait(config.RETENTION_INTERVAL_MS - t)

    # Forget keys pressed before the test screen, so only presses made after it appears count
    exp.keyboard.clear()

    # Test array stays until F or J is pressed, but at most TEST_ARRAY_MS (2000 ms, as in the paper)
    test_canvas.present()
    key, rt = exp.keyboard.wait(keys=list(responses), duration=config.TEST_ARRAY_MS)

    if key is None:   # no key pressed within the time limit
        return "none", None
    return responses[key], rt

