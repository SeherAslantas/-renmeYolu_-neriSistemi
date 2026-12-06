
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Learning Path Recommendation",
    page_icon="🎓",
    layout="centered"
)

model = joblib.load("learning_path_model.pkl")

st.title("🎓 Personalized Learning Path Recommendation")
st.write("Discover the most suitable learning path based on your learning profile.")

st.subheader("Student Information")

proficiency = st.selectbox(
    "Proficiency Level",
    ["Beginner", "Intermediate", "Advanced"]
)

learning_goal = st.selectbox(
    "Learning Goal",
    ["Writing", "Speaking", "Exam Preparation", "Reading"]
)

engagement = st.slider("Engagement Score", 0.0, 1.0, 0.5)
vocabulary = st.selectbox(
    "Vocabulary Complexity",
    ["Low", "Medium", "High"]
)

topic = st.slider("Topic Relevance", 0.0, 1.0, 0.5)
quiz = st.slider("Quiz Score", 0.0, 1.0, 0.5)
reading = st.number_input("Reading Speed (WPM)", 0, 500, 100)
prerequisite = st.number_input("Prerequisite Depth", 0, 500, 100)
interaction = st.slider("Concept Interaction Strength", 0, 10, 5)
mastery = st.slider("Mastery Level", 0.0, 1.0, 0.5)
feedback = st.slider("Feedback Score", 0.0, 1.0, 0.5)

if st.button("Recommend Learning Path"):

    proficiency_map = {
        "Beginner": 1,
        "Intermediate": 2,
        "Advanced": 3
    }

    goal_map = {
        "Exam Preparation": 0,
        "Reading": 1,
        "Speaking": 2,
        "Writing": 3
    }

    vocabulary_map = {
        "High": 0,
        "Low": 1,
        "Medium": 2
    }

    input_data = pd.DataFrame([{
        "proficiency_level": proficiency_map[proficiency],
        "learning_goal": goal_map[learning_goal],
        "engagement_score": engagement,
        "vocabulary_complexity": vocabulary_map[vocabulary],
        "topic_relevance": topic,
        "quiz_score": quiz,
        "reading_speed_wpm": reading,
        "prerequisite_depth": prerequisite,
        "concept_interaction_strength": interaction,
        "mastery_level": mastery,
        "feedback_score": feedback
    }])

    prediction = model.predict(input_data)[0]

    st.success(f"Recommended Learning Path: {prediction}")

    descriptions = {
        "Accelerated_Path": "Advanced learning activities and faster progress.",
        "Balanced_Path": "A balanced combination of theory and practice.",
        "Foundational_Path": "Focus on fundamental concepts and basic skills.",
        "Guided_Path": "Structured learning with step-by-step guidance.",
        "Reinforcement_Path": "Additional exercises and practice to strengthen knowledge."
    }

    st.info(descriptions.get(prediction, "Recommended learning path."))
