def get_recommendations(
    attendance,
    study_hours,
    assignment_score,
    previous_score,
    predicted_score,
):
    recommendations = []

    if attendance < 75:
        recommendations.append(
            "Raise attendance above 75%. Missed classes are pulling the predicted score down."
        )
    else:
        recommendations.append(
            "Attendance is in a good range. Keep attending consistently."
        )

    if study_hours < 2:
        recommendations.append(
            "Increase daily study time. Aim for at least 2 focused hours."
        )
    elif study_hours < 4:
        recommendations.append(
            "Add about one more hour of daily study, with short breaks."
        )
    else:
        recommendations.append(
            "Study time looks solid. Use it for revision and practice questions."
        )

    if assignment_score < 60:
        recommendations.append(
            "Redo weaker assignments and ask for feedback before the next submission."
        )
    else:
        recommendations.append(
            "Assignment scores are supporting the prediction. Keep submitting complete work."
        )

    if previous_score < 60:
        recommendations.append(
            "Review earlier topics that scored below 60 before starting new material."
        )

    if predicted_score < 40:
        recommendations.append(
            "Work on attendance, daily study, and assignments together. Small gains in each will move the score."
        )
    elif predicted_score < 70:
        recommendations.append(
            "The prediction is in the average band. Improving the weakest input above is the fastest way into the good band."
        )
    else:
        recommendations.append(
            "The prediction is in the good band. Keep these habits and review mistakes from practice work."
        )

    return recommendations
