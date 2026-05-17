import pandas as pd


def find_similar_cases(user_option, dataset):

    filtered = dataset[
        (abs(dataset["benefit"] - user_option["benefit"]) <= 2) &
        (abs(dataset["risk"] - user_option["risk"]) <= 2) &
        (abs(dataset["feasibility"] - user_option["feasibility"]) <= 2)
    ]

    return filtered