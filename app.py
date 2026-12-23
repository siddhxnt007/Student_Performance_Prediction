from pathlib import Path
import pickle
import pandas as pd
import streamlit as st

from recommendations import get_recommendations

BASE_DIR = Path(__file__).resolve().parent
MODEL_FILE = BASE_DIR / "model" / "student_model.pkl"
DATA_FILE = BASE_DIR / "data" / "student_data.csv"

st.set_page_config(
    page_title = "Student Performance Predictor",
    page_icon = "🎓",
    layout = "wide"
)

@st.cache_resource
def load_model():
    with MODEL_FILE.open("rb") as file:
        return pickle.load(file)
    
st.title("Student Performance Prediction System")

st.write(
    "Predict expected academic performance and receive "
    "Personalized study recomendations"
         )

st.info(
    "This demonstration uses synthetic sample data."
    "Predictions are estimates, not guaranteed exam results."
)

if not MODEL_FILE.exists():
    st.error(
        "Trained model not found. Please run generate dataset.py"
        "and train_model.py before starting application."
    )
    st.stop()

try:
    model_data = load_model()
    model = model_data["model"]
    feature = model_data["features"]
except(OSError, pickle.UnpicklingError, KeyError, EOFError) as error:
    st.error(f"Unable to load the trained model:{error}")
    st.stop

st.subheader("Enter Students Details:")

with st.form("student_form"):
    col1,col2 = st.columns(2)

    with col1:
        attendance = st.number_input(
            "Attendance (%)",
            min_value = 0.0,
            max_value = 100.0,
            value = 80.0,
            step = 1.0
        )

        study_hours = st.number_input(
            "Daily Study Hours",
            min_value = 0.0,
            max_value = 24.0,
            value = 3.0,
            step = 0.5
        )

    with col2:
        assignment_score = st.input(
            "Assignment Score (out of 100)",
            min_value = 0.0,
            max_value = 100.0,
            value = 75.0,
            step = 1.0
        )

        previous_score = st.number_input(
            "Previous Score (out of 100)",
            min_value = 0.0,
            max_value = 100.0,
            value = 70.0,
            step = 1.0
        )

        submitted = st.form_submit_button(
            "Predict Performance",
            type = "Primary",
            use_container_width = True
        )

        if submitted:
            student_data = pd.DataFrame(
                [[
                    attendance,
                    study_hours,
                    assignment_score,
                    previous_score
                ]],
                columns = [
                    attendance,
                    study_hours,
                    assignment_score,
                    previous_score
                ]
            )
            student_data = student_data[feature]
            
            predicted_score = float(model.predict(student_data)[0])
            predicted_score = max(0.0,min(100.0,predicted_score))
            if predicted_score < 40:
                category = "Needs Improvement"
            elif predicted_score < 70:
                category = "Average"
            else:
                category = "Good"
            st.divider()
            st.subheader("Predicted Results")
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Predicted Final Score",
                    f"{predicted_score:.1f} / 100"
                )
            with col2:
                st.metric("Performance Category",
                          category
                )
                st.progress(int(round(predicted_score)))
                st.subheader("Personalised Learning Recommendations")
                recommendations = get_recommendations(
                    attendance = attendance,
                    study_hours = study_hours,
                    assignment_score = assignment_score,
                    previous_score = previous_score,
                    predicted_score = predicted_score
                )
                for recommendation in recommendations:
                    st.markdown(f"-{recommendation}")
st.divider()
st.subheader("Data Analysis")

if DATA_FILE.exists():
    data = pd.read_csv(DATA_FILE)

    col1, col2 = st.columns(2)

    with col1:
        st.write("First 10 Student Records")
        st.dataframe(
            data.head(10),
            use_container_width = True
        )

    with col2:
        st.write("Study Hours vs Final Score")
        st.scatter_chart(
            data,
            x = "study_hours",
            y = "final_score"
        )

    st.write("Average Score by Attendance Range.")

    data["attendance_range"] = pd.cut(
        data["attendance"],
        bins = [0, 50, 60, 70, 80, 90, 100],
        include_lowest = True
    )

    average_scores = (
        data.groupby(
            "attendance_range",
            observed = False
        )["final_score"]
        .mean()
        .dropna
    )

    st.bar_chart(average_scores)

else:
    st.warning(
        "Dataset not found. Run generate_dataset.py first"
    )


st.sidebar.title("Model Information")
st.sidebar.write("Algorithm: Random Forest Regressor")

st.sidebar.metric(
    "Test MAE",
    f"{model_data['mae']:.2f}"
)

st.sidebar.metric(
    "Test R2 Score",
    f"{model_data['r2']:.3f}"
)

st.sidebar.caption(
    "Evaluation metrics are based on synthetic sample data."
)
                