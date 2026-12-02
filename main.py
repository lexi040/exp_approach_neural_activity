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

xpy.stimuli.FixCross()

xpy.control.end()