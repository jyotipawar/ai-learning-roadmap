# Purpose : Store resuable learning-related functions

def display_learning_profile(profile):
    print("AI Learning Profile")
    print("--------------------------")
    print("Name:", profile["name"])
    print("Goal:", profile["goal"])
    print("Daily Study Hours:", profile["daily_study_hours"])
    print("Study Days per Week:", profile["study_days_per_week"])
    print("Current Week:", profile["current_week"])
    print("Topics to learn:")
    
    for topic in profile["topics"]:
        print("-", topic)
        
def calcuate_weekly_hours(daily_hours, study_days):
    total_hours=daily_hours * study_days
    return total_hours
        
def display_weekly_hours(profile):
    weekly_hours=calcuate_weekly_hours(
        profile["daily_study_hours"],
        profile["study_days_per_week"]
        )
    
    print("---------------------------------")
    print("Total study hours this week:", weekly_hours)
    
def display_current_focus(profile):
    print("-------------------")
    print("Current focus:")
    print("This week you are focusing on Python foundation.")
    print("Main goal:", profile["goal"])
    
def calculate_weekly_progress(profile):
    completed_days=profile["completed_days"]
    total_days=profile["study_days_per_week"]
    
    progress=completed_days/total_days*100
    return progress
    
def display_weekly_progress(profile):
    progress = calculate_weekly_progress(profile)

    print("-------------------")
    print("Weekly progress:", progress, "%")