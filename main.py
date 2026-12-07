#imports
import expyriment as xpy
import config
import utils

xpy.control.set_develop_mode() 

exp = xpy.design.Experiment(
    name = config.EXPERIMENT_NAME,
    background_colour = config.BACKGROUND,
    foreground_colour = config.FOREGROUND
)

xpy.control.initialize(exp)

fixation = xpy.stimuli.FixCross()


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

left_array = utils.make_array(config.SET_SIZE, "left")
right_array = utils.make_array(config.SET_SIZE, "right")

memory_arrays = {"left": left_array, "right": right_array}

test_arrays = dict(memory_arrays)
changed_index = None

if trial_type == "different":
    test_arrays[cued_side], changed_index = utils.make_array_1SQ_changed(memory_arrays[cued_side])

test_canvas = utils.build_canvas([test_arrays["left"], test_arrays["right"]], fixation, exp.screen.size)
test_canvas.preload()


memory_canvas = utils.build_canvas([left_array, right_array], fixation, exp.screen.size)


memory_canvas.present()
exp.clock.wait(8000)
fixation.present()
exp.clock.wait(1000)
test_canvas.present()
exp.clock.wait(8000)


print(cued_side, trial_type, "changed square:", changed_index)

xpy.control.end()