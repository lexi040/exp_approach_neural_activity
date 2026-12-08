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



instructions = xpy.stimuli.TextScreen(
    heading="Working memory experiment",
    text="Press SPACE to start.",
)


practice_done = xpy.stimuli.TextScreen("Practice is over", "Press SPACE to start the experiment.")
break_screen = xpy.stimuli.TextScreen("Break time!", "Short break OR press SPACE to continue the experiment")
end_screen = xpy.stimuli.TextScreen("Experiment is over!", "Thank you!")

for stimulus in (instructions, fixation, practice_done, break_screen, end_screen):
    stimulus.preload()

RESPONSES = {
    getattr(xpy.misc.constants, "K_" + config.SAME_KEY_NAME): "same",
    getattr(xpy.misc.constants, "K_" + config.DIFFERENT_KEY_NAME): "different",
}

xpy.control.start(skip_ready_screen=True)
instructions.present()
exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

response, rt = utils.run_trial(exp, fixation, RESPONSES, "left", "different")
print(response, rt)



xpy.control.end()