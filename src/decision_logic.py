def rank_options(options):
    ranked = sorted(
        options,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked


def detect_close_decisions(ranked):
    if len(ranked) < 2:
        return False

    diff = abs(ranked[0]["score"] - ranked[1]["score"])

    return diff <= 1