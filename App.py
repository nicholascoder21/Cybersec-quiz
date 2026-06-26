import streamlit as st

st.title("Cybersecurity & Digital Forensics Quiz")

score = 0

# Question 1
q1 = st.radio(
    "1. What are the two main areas covered by this diploma?",
    [
        "Accounting and Finance",
        "Cybersecurity and Digital Forensics",
        "Sports and Wellness",
        "Marketing and Business"
    ]
)

# Question 2
q2 = st.radio(
    "2. Which of the following is an important role of a cybersecurity professional?",
    [
        "Protecting systems and data from cyber threats",
        "Designing sports equipment",
        "Managing hotel operations",
        "Teaching music"
    ]
)

# Question 3
q3 = st.radio(
    "3. Digital forensics mainly involves:",
    [
        "Creating social media advertisements",
        "Investigating and analysing digital evidence",
        "Designing buildings",
        "Manufacturing computer hardware"
    ]
)

# Question 4
q4 = st.radio(
    "4. Which of these qualities does the course value?",
    [
        "Vigilance and adaptability",
        "Singing ability",
        "Artistic drawing skills only",
        "Cooking skills"
    ]
)

# Question 5
q5 = st.radio(
    "5. What is one possible career pathway for graduates of this diploma?",
    [
        "Cybersecurity Analyst",
        "Chef",
        "Pilot",
        "Architect"
    ]
)

if st.button("Submit Quiz"):

    if q1 == "Cybersecurity and Digital Forensics":
        score += 1

    if q2 == "Protecting systems and data from cyber threats":
        score += 1

    if q3 == "Investigating and analysing digital evidence":
        score += 1

    if q4 == "Vigilance and adaptability":
        score += 1

    if q5 == "Cybersecurity Analyst":
        score += 1

    st.success(f"You scored {score}/5!")
