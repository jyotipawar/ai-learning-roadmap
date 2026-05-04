#Pupose: Start the Day 2 Python Program

from profile_data import learner_profile
from learning_utils import (
    display_learning_profile,
    display_weekly_hours,
    display_current_focus,
    display_weekly_progress
)

display_learning_profile(learner_profile)
display_weekly_hours(learner_profile)
display_current_focus(learner_profile)
display_weekly_progress(learner_profile)