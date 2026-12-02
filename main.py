#imports
import expyriment as xpy
import config

xpy.control.set_develop_mode() 

exp = xpy.design.Experiment(
    name = config.EXPERIMENT_NAME,
    background_color = config.BACKGROUND,
    foreground_color = config.FOREGROUND
)

xpy.control.initialize(exp)

xpy.control.end()