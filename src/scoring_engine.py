from src.utils import TIME_MAPPING

def score_option(option, weights):
    benefit_score = option["benefit"] * weights["benefit_weight"]
    risk_score = option["risk"] * weights["risk_weight"]
    feasibility_score = option["feasibility"] * weights["feasibility_weight"]

    time_value = TIME_MAPPING.get(option["time_horizon"], 5)
    time_score = time_value * weights["time_weight"]

    final_score = (
        benefit_score
        - risk_score
        + feasibility_score
        + time_score
    )

    confidence = calculate_confidence(
        option,
        final_score
    )

    return round(final_score, 2), confidence


def calculate_confidence(option, score):
    confidence = 50

    confidence += option["feasibility"] * 3
    confidence -= option["risk"] * 2

    if score > 7:
        confidence += 10

    confidence = max(0, min(100, confidence))

    return confidence