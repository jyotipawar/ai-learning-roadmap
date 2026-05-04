# main.py
# Purpose: Learn JSON basics and file writing


import json


learner_profile = {
    "name": "Jyoti",
    "goal": "AI Application Developer",
    "daily_study_hours": 2,
    "current_week": 1,
    "current_day": 4,
    "completed": False,
    "topics": [
        "Python for production",
        "JSON",
        "File handling",
        "REST API basics"
    ],
    "progress": {
        "completed_days": 4,
        "total_days": 5,
        "percentage": 80
    }
}


def write_profile_to_json_file(profile, file_name):
    with open(file_name, "w") as file:
        json.dump(profile, file, indent=4)

    print("Profile written successfully to", file_name)

def read_profile_from_json_file(file_name):
    with open(file_name, "r") as file:
        profile = json.load(file)

    return profile
   
def display_profile(profile):
    print("AI Learning Profile")
    print("-------------------")
    print("Name:", profile["name"])
    print("Goal:", profile["goal"])
    print("Daily Study Hours:", profile["daily_study_hours"])
    print("Current Week:", profile["current_week"])
    print("Current Day:", profile["current_day"])
    print("Completed:", profile["completed"])
    print("Progress:", profile["progress"]["percentage"], "%")
    print("Topics:")

    for topic in profile["topics"]:
        print("-", topic)

write_profile_to_json_file(learner_profile, "learner_profile.json")

loaded_profile = read_profile_from_json_file("learner_profile.json")

print()
display_profile(loaded_profile)

json_text = json.dumps(learner_profile, indent=4)

print()
print("JSON string:")
print(json_text)