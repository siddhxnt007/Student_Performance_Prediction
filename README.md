Student Performance Prediction System

Predicts a student's expected final score from attendance, study hours, assignment score and previous score, and gives personalised study recommendations. Built with a Random Forest regression model and a Streamlit web app.

Note: This project uses a synthetic dataset created by generate_dataset.py for demonstration. Predictions are estimates, not guaranteed exam results.


Problem Statement

Teachers and students often notice a drop in performance only after the exam results arrive. This project predicts the expected final score early, so that students who need support can be identified and guided in time.

Features
Predicts the final score (out of 100) from four inputs
Classifies the result as Needs Improvement (below 40), Average (40 to 69) or Good (70 and above)
Gives personalised study recommendations based on the student's inputs
Interactive data analysis: sample records, study hours vs final score, and average score by attendance range
Shows model accuracy (MAE and R2) in the sidebar
Input Features and Target
Feature	Description
attendance	Attendance percentage (0 to 100)
study_hours	Daily study hours
assignment_score	Assignment score (out of 100)
previous_score	Previous exam score (out of 100)
final_score	Target: final score (out of 100)
Approach
Data: generate_dataset.py creates a synthetic dataset (data/student_data.csv).
Validation: train_model.py checks that all required columns exist, drops missing rows and requires at least 10 valid records.
Split: 80% training and 20% testing (random_state=42).
Model: Random Forest Regressor (100 trees, maximum depth 10).
Evaluation: Mean Absolute Error (MAE) and R2 score on the test set.
Deployment: The trained model is saved to models/student_model.pkl and loaded by the Streamlit app.
Results
Metric	Value
MAE	[add value from train_model.py]
R2 Score	[add value from train_model.py]

Run python train_model.py and copy the printed MAE and R2 into this table.

Limitations
The data is synthetic, so the model learns the relationships built into the generator, not real student behaviour. Results on real student data would differ.
Only four inputs are used. Real performance also depends on factors such as health, teaching quality and exam difficulty.
The score is an estimate and should support, not replace, a teacher's judgement.
Future Improvements
Train on a real student performance dataset and compare more models (Linear Regression, Gradient Boosting)
Add feature importance and cross-validation
Let teachers upload a class file and predict for all students at once
Project Structure
Student_Performance_Prediction/
├── data/
│   └── student_data.csv        # created by generate_dataset.py
├── models/
│   └── student_model.pkl       # created by train_model.py
├── app.py                      # Streamlit web app
├── generate_dataset.py         # creates the synthetic dataset
├── train_model.py              # trains and saves the model
├── recommendations.py          # personalised study recommendations
├── requirement.txt
└── README.md
How to Run
bash
# 1. Create and activate a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 2. Install dependencies
pip install -r requirement.txt

# 3. Create the dataset
python generate_dataset.py

# 4. Train the model
python train_model.py

# 5. Start the app
streamlit run app.py
Tech Stack

Python, Pandas, Scikit-learn, Streamlit

