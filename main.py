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
xpy.control.defaults.window_size = (1400, 900)   # develop mode only
xpy.control.initialize(exp)

fixation = xpy.stimuli.FixCross()

same_key = config.SAME_KEY_NAME.upper()
diff_key = config.DIFFERENT_KEY_NAME.upper()

# Instructions explain the task and the keys
instructions = xpy.stimuli.TextScreen(
    heading="Working memory experiment",
    text=(
        "Keep your eyes on the cross in the middle.\n\n"
        "An arrow shows which side to remember.\n"
        "Then coloured squares flash on both sides.\n"
        "Remember the colours of the squares on the side the arrow pointed to.\n\n"
        "When the squares come back, press:\n"
        f"{same_key} if they are the SAME\n"
        f"{diff_key} if one square CHANGED colour\n\n"
        "We start with a few practice trials.\n"
        "Press SPACE to start."
    ),
)


practice_done = xpy.stimuli.TextScreen("Practice is over", "Press SPACE to start the experiment.")
break_screen = xpy.stimuli.TextScreen("Break time!", "Take a short break. Press SPACE when you are ready to continue.")
end_screen = xpy.stimuli.TextScreen("Experiment is over!", "Thank you!")

for stimulus in (instructions, fixation, practice_done, break_screen, end_screen):
    stimulus.preload()

# Columns of the data file, one row per trial.
# Expyriment adds subject_id at the front by itself.
# Must be declared before xpy.control.start(), because exp.data only exists after start().
# block = "practice" or "main", so practice trials can be left out of the analysis
exp.add_data_variable_names(["block", "experiment", "trial", "set_size", "cued_side", "trial_type", "response", "correct", "rt"])

RESPONSES = {
    getattr(xpy.misc.constants, "K_" + config.SAME_KEY_NAME): "same",
    getattr(xpy.misc.constants, "K_" + config.DIFFERENT_KEY_NAME): "different",
}


def run_and_save(block, experiment, trial_number, set_size, cued_side, trial_type):
    """Run one trial and save its row to the data file."""
    response, rt = utils.run_trial(exp, fixation, RESPONSES, set_size, cued_side, trial_type)
    # 1 if the answer matches the trial type, 0 if wrong or no answer ("none")
    correct = int(response == trial_type)
    # save one row per trial to data/<file>.xpd
    exp.data.add([block, experiment, trial_number, set_size, cued_side, trial_type, response, correct, rt])


xpy.control.start(skip_ready_screen=True)
instructions.present()
exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

# ---- Practice: random side and trial type each time ----
for trial_number in range(1, config.PRACTICE_TRIALS + 1):
    run_and_save("practice", 0, trial_number, config.PRACTICE_SET_SIZE,
                 random.choice(config.SIDES), random.choice(config.TRIAL_TYPES))

practice_done.present()
exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

# ---- Main trials: Experiment 1, then 2, then 3 ----
n_experiments = len(config.EXPERIMENTS)
for part, (experiment, set_sizes) in enumerate(config.EXPERIMENTS.items(), start=1):

    # Every combination of set size, side and trial type, TRIALS_PER_CONDITION times each
    trials = []
    for set_size in set_sizes:
        for cued_side in config.SIDES:
            for trial_type in config.TRIAL_TYPES:
                for repetition in range(config.TRIALS_PER_CONDITION):
                    trials.append((set_size, cued_side, trial_type))
    random.shuffle(trials)   # random order within this experiment

    for trial_number, (set_size, cued_side, trial_type) in enumerate(trials, start=1):
        run_and_save("main", experiment, trial_number, set_size, cued_side, trial_type)

        # break every BREAK_EVERY trials, but not after the last one of this part
        if trial_number % config.BREAK_EVERY == 0 and trial_number < len(trials):
            break_screen.present()
            exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

    # between parts: neutral progress screen (no "harder"/"easier" hints)
    if part < n_experiments:
        part_done = xpy.stimuli.TextScreen(
            f"Part {part} of {n_experiments} done",
            "Take a short break. Press SPACE when you are ready to continue.")
        part_done.present()
        exp.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

end_screen.present()
exp.clock.wait(2000)   # show the thank-you screen for 2 s

xpy.control.end()

