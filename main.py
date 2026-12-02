#imports
import expyriment as xpy
import config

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



for stimulus in (instructions, fixation):
    stimulus.preload()

xpy.control.start(skip_ready_screen=True)
instructions.present()
exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])
fixation.present()
exp.clock.wait(1000)
xpy.control.end()