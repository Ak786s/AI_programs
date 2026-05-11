def evaluate_employee():
    print("Employee Performance Evaluation System\n")

    productivity = int(input("Enter productivity score (1-10): "))
    teamwork = int(input("Enter teamwork score (1-10): "))
    punctuality = int(input("Enter punctuality score (1-10): "))
    communication = int(input("Enter communication score (1-10): "))

    avg_score = (productivity + teamwork + punctuality + communication) / 4

    if avg_score >= 9:
        rating = "Excellent"
        recommendation = "Promotion and bonus recommended."

    elif avg_score >= 7:
        rating = "Good"
        recommendation = "Eligible for increment."

    elif avg_score >= 5:
        rating = "Average"
        recommendation = "Needs improvement with training."

    else:
        rating = "Poor"
        recommendation = "Performance improvement plan required."

    print("\n--- Evaluation Result ---")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Performance Rating: {rating}")
    print(f"Recommendation: {recommendation}")


evaluate_employee()