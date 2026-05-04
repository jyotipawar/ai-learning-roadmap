print("Welcome to Day 1 AI Learning")
name="Jyoti"
age=37
goal="AI Engineer"

print(name)
print(age)
print(goal)

course_name="AI Roadmap"
week_numer=1
daily_hours=2.0
is_started=True

print(course_name)
print(week_numer)
print(daily_hours)
print(is_started)

topics=["python","FastAPI","LLM","RAG","Docker"]

print(topics)
print(topics[0])
print(topics[3])
print(topics[4])

topics.append("Cloud Development")
print(topics)

student={
"name":"Jyoti",
"goal":"AI Engineer",
"daily_hours":2,
}

print(student)
print(student["name"])
print(student["goal"])

def greet_user(name):
    print("Greetings to new AI Engineer",name)
    
greet_user("Jyoti")
topics.append("Prompt Engineering")
topics.append("AI Counsulting skills")

learning_profile={
"name":name,
"age":age,
"goal":goal,
"daily_study_hours":daily_hours,
"current_week":week_numer,
"topics":topics
}

def display_learning_profile(profile):
    profile["name"]="Yadnesh"
    print("----------------------------------------------")
    print("Name:",profile["name"])
    print("Age:",profile["age"])
    print("Goal:",profile["goal"])
    print("Daily Study Hours:",profile["daily_study_hours"])
    print("Current Week", profile["current_week"])
    print("Topics to learn:")
    for topic in profile["topics"]:
        print("-",topic)
        
display_learning_profile(learning_profile)
    
    
    
    
