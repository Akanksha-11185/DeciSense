def generate_explanation(option, similar_cases_count):

    explanation = []

    if option["benefit"] >= 8:
        explanation.append("offers high upside")

    if option["risk"] >= 7:
        explanation.append("has elevated risk")

    if option["feasibility"] >= 8:
        explanation.append("is highly feasible")

    if option["time_horizon"] == "long":
        explanation.append("supports long-term growth")

    if similar_cases_count > 0:
        explanation.append(
            f"matches {similar_cases_count} historical cases"
        )

    text = ", ".join(explanation)

    return (
        f"{option['name']} {text}. "
        f"Confidence: {option['confidence']}%"
    )