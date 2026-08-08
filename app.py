import json




# Load course catalogue
with open("courses.json", "r") as file:
    courses = json.load(file)


print("=" * 50)
print("       AI COURSE RECOMMENDATION AGENT")
print("=" * 50)

background = input("\nEnter your background: ")
skills_input = input("Enter your current skills (comma separated): ")
goal = input("Enter your career goal: ")

skills = [skill.strip().lower() for skill in skills_input.split(",")]

print("\nAnalyzing your profile...")
print("Background:", background)
print("Current Skills:", skills)
print("Career Goal:", goal)
career_requirements = {
    "data scientist": [
        "python",
        "sql",
        "statistics",
        "pandas",
        "numpy",
        "machine learning",
        "scikit-learn"
    ],

    "machine learning engineer": [
        "python",
        "numpy",
        "pandas",
        "machine learning",
        "scikit-learn",
        "deep learning"
    ],

    "data analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "data visualization",
        "statistics"
    ]
}
goal_key = goal.lower().strip()

if goal_key not in career_requirements:
    print("\nSorry, this career goal is not currently supported.")
    print("Supported goals:")
    
    for career in career_requirements:
        print("-", career.title())
    
    exit()

required_skills = career_requirements[goal_key]

missing_skills = [
    skill for skill in required_skills
    if skill not in skills
]

print("\nRequired skills:")
print(required_skills)

print("\nYour missing skills:")
print(missing_skills)
recommended_courses = []

for course in courses:
    course_skills = [
        skill.lower()
        for skill in course["skills"]
    ]

    if any(skill in missing_skills for skill in course_skills):
        recommended_courses.append(course)
        level_order = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

recommended_courses.sort(
    key=lambda course: level_order[course["level"]]
)
print("\n" + "=" * 50)
print("        RECOMMENDED LEARNING PATH")
print("=" * 50)

for index, course in enumerate(recommended_courses, start=1):
    print(f"\n{index}. {course['name']}")
    print(f"   Level: {course['level']}")
    print(f"   Skills: {', '.join(course['skills'])}")
    career_requirements = {
    "data scientist": [
        "python",
        "sql",
        "statistics",
        "pandas",
        "numpy",
        "machine learning",
        "scikit-learn"
    ],

    "machine learning engineer": [
        "python",
        "numpy",
        "pandas",
        "machine learning",
        "scikit-learn",
        "deep learning"
    ],

    "data analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "data visualization",
        "statistics"
    ]
}
    goal_key = goal.lower().strip()

if goal_key not in career_requirements:
    print("\nSorry, this career goal is not currently supported.")
    print("Supported goals:")

    for career in career_requirements:
        print("-", career.title())

    exit()

required_skills = career_requirements[goal_key]

missing_skills = [
    skill for skill in required_skills
    if skill not in skills
]

print("\nRequired skills:")
print(required_skills)

print("\nYour missing skills:")
print(missing_skills)
recommended_courses = []

for course in courses:
    course_skills = [
        skill.lower()
        for skill in course["skills"]
    ]

    if any(skill in missing_skills for skill in course_skills):
        recommended_courses.append(course)
        level_order = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

recommended_courses.sort(
    key=lambda course: level_order[course["level"]]
)
print("\n" + "=" * 50)
print("        RECOMMENDED LEARNING PATH")
print("=" * 50)

for index, course in enumerate(recommended_courses, start=1):
    print(f"\n{index}. {course['name']}")
    print(f"   Level: {course['level']}")
    print(f"   Skills: {', '.join(course['skills'])}")
    print("\n" + "=" * 50)
print("             PERSONALIZED AI ANALYSIS")
print("=" * 50)

for index, course in enumerate(recommended_courses, start=1):

    course_skills = [
        skill.lower()
        for skill in course["skills"]
    ]

    matching_missing_skills = [
        skill for skill in course_skills
        if skill in missing_skills
    ]

    print(f"\n{index}. {course['name']}")

    print("   Why this course:")
    
    if matching_missing_skills:
        print(
            "   This course is recommended because it helps "
            "develop the missing skill(s): "
            + ", ".join(matching_missing_skills)
            + "."
        )

    if course["level"] == "Beginner":
        print(
            "   It provides a foundational skill needed "
            "before progressing to advanced topics."
        )

    elif course["level"] == "Intermediate":
        print(
            "   It builds practical skills required for "
            f"a {goal.title()} career."
        )

    else:
        print(
            "   It is an advanced topic that can be studied "
            "after completing the foundational courses."
        )