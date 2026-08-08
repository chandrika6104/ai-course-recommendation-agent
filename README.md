# AI Course Recommendation Agent

## 1. Overview

The AI Course Recommendation Agent creates a personalized
learning path for students based on their background, current
skills, and career goal.

The system identifies missing skills, matches them with a
course catalogue, and generates an ordered learning path with
reasons for each recommendation.

## 2. Problem Statement

Students often know their desired career but may not know
which skills they need to learn or which topics they should
study first.

This project helps students identify their skill gaps and
provides a structured learning path.

## 3. Features

- Takes student background as input
- Takes current skills as input
- Takes career goal as input
- Identifies missing skills
- Matches missing skills with courses
- Creates an ordered learning path
- Provides reasons for course recommendations
- Supports multiple career paths

## 4. Technology Used

- Python
- JSON
- Rule-based recommendation system

## 5. Project Structure

AI-Course-Recommendation-Agent/

├── app.py
├── courses.json
├── README.md
└── .gitignore

## 6. How It Works

Student Profile
       ↓
Current Skills + Career Goal
       ↓
Required Career Skills
       ↓
Skill Gap Analysis
       ↓
Course Catalogue
       ↓
Course Matching
       ↓
Learning Path
       ↓
Personalized Recommendation

## 7. Installation

Make sure Python 3 is installed.

Run the following command:

python app.py

No external API key is required.

## 8. Sample Input

Background:
B.Tech Information Science

Current Skills:
Python, SQL

Career Goal:
Data Scientist

## 9. Sample Output

Recommended Learning Path:

1. Statistics for Data Science
2. Pandas and NumPy
3. Machine Learning
4. Scikit-learn
5. Machine Learning Projects

The system also explains why each course is recommended.

## 10. Sample Student Profiles

### Profile 1

Background:
B.Tech Information Science

Skills:
Python, SQL

Goal:
Data Scientist

### Profile 2

Background:
B.Tech Computer Science

Skills:
Python

Goal:
Machine Learning Engineer

### Profile 3

Background:
B.Com

Skills:
SQL, Excel

Goal:
Data Analyst

### Profile 4

Background:
B.Tech Information Science

Skills:
Python, NumPy, Pandas, Machine Learning

Goal:
Machine Learning Engineer

## 11. Recommendation Method

The system compares the student's current skills with the
skills required for the selected career.

Missing skills are identified and matched with courses from
the course catalogue.

Courses are ordered according to their difficulty level:

Beginner → Intermediate → Advanced

## 12. Design Tradeoffs

A lightweight rule-based approach was selected because it is
fast, reproducible, easy to understand, and does not require
model training or external API access.

The course catalogue can be expanded with additional courses,
skills, prerequisites, and career paths.

## 13. Limitations

The current system supports a limited number of career paths.

The course catalogue is manually created.

Recommendations depend on the quality and coverage of the
course catalogue.

The system does not currently retrieve live courses from
online learning platforms.

## 14. Future Improvements

- Add more career paths
- Add a larger course catalogue
- Add course duration
- Add personalized difficulty levels
- Add a web interface
- Integrate an LLM for richer explanations
- Integrate online learning platforms