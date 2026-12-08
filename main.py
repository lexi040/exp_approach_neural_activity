#imports
import expyriment as xpy
import config
import utils
import random

xpy.control.set_develop_mode() 

exp = xpy.design.Experiment(
    name = config.EXPERIMENT_NAME,
    background_colour = config.BACKGROUND,
    foreground_colour = config.FOREGROUND
)

xpy.control.initialize(exp)

fixation = xpy.stimuli.FixCross()
arrow = xpy.stimuli.TextLine(text="←", text_size=50)
soa = random.randint(config.SOA_MIN_MS, config.SOA_MAX_MS)


instructions = xpy.stimuli.TextScreen(
    heading="Working memory experiment",
    text="Press SPACE to start.",
)


practice_done = xpy.stimuli.TextScreen("Practice is over", "Press SPACE to start the experiment.")
break_screen = xpy.stimuli.TextScreen("Break time!", "Short break OR press SPACE to continue the experiment")
end_screen = xpy.stimuli.TextScreen("Experiment is over!", "Thank you!")

for stimulus in (instructions, fixation, practice_done, break_screen, end_screen):
    stimulus.preload()

xpy.control.start(skip_ready_screen=True)
instructions.present()
exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])


cued_side = "left"
trial_type = "different"

cue_canvas = utils.build_cue(cued_side, fixation, exp.screen.size)
cue_canvas.preload()

left_array = utils.make_array(config.SET_SIZE, "left")
right_array = utils.make_array(config.SET_SIZE, "right")

memory_arrays = {"left": left_array, "right": right_array}

test_arrays = dict(memory_arrays)
changed_index = None



if trial_type == "different":
    test_arrays[cued_side], changed_index = utils.make_array_1SQ_changed(memory_arrays[cued_side])

test_canvas = utils.build_canvas(
    [test_arrays["left"], test_arrays["right"]],
    fixation, exp.screen.size
)

# Response reminder
response_hint = xpy.stimuli.TextLine(
    text="[F] Same     [J] Different",
    text_size=20,
    position=(0, -exp.screen.size[1] // 2 + 40)
)

response_hint.plot(test_canvas)

test_canvas.preload()


memory_canvas = utils.build_canvas([left_array, right_array], fixation, exp.screen.size)

# Initial fixation
fixation.present()
exp.clock.wait(config.FIX_BETWEEN_TRIALS_MS)

# Arrow cue
cue_canvas.present()
exp.clock.wait(config.CUE_ARROW_MS)

# Remaining SOA
fixation.present()
exp.clock.wait(soa - config.CUE_ARROW_MS)

#memmory array
memory_canvas.present()
exp.clock.wait(config.MEMORY_MS)

#retention interval
fixation.present()
exp.clock.wait(config.RETENTION_INTERVAL_MS)

test_canvas.present()
response, rt = exp.keyboard.wait(
    keys=[xpy.misc.constants.K_f, xpy.misc.constants.K_j]
)


print(cued_side, trial_type, "changed square:", changed_index)
print("Original colour:", memory_arrays[cued_side]["col"][changed_index])
print("New colour:", test_arrays[cued_side]["col"][changed_index])
print("Position:", memory_arrays[cued_side]["pos"][changed_index])

xpy.control.end()