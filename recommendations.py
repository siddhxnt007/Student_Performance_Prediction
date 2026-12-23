def get_recommendations(
        attendance,
        study_hours,
        assignment_score,
        previous_score
):
    recommendations = []
    if attendance < 75:
        recommendations.append(
            "Improve attendance and attend classes regularly."
        )
    if study_hours < 2:(
        recommendations.append(
            "createa daily schedule and incraese focused study time."
        )
    )
    if assignment_score < 60:
        recommendations.append(
            "Revise previous lessons solve practice questions."
        )
    if previous_score < 50:
        recommendations.append(
            "Revise previous lessons and solve practice questions"
        )
    if predicted_score < 40:
        recommendations.append(
            "Follow a structured revision plan and seek help from a teacher."
        )
    elif predicted_score < 70:
        recommendations.append(
            "Practice more questions and take weekly mock tests."
        )
    else:
        recommendations.append(
            "Maintain consistent study habits and practice advanced question."
        )
    if not recommendations:
        recommendations.append(
            "Keep following your study routine and monitor your progress."
        )
    return recommendations


    