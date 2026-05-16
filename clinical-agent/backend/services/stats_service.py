import numpy as np
from scipy.stats import shapiro

def check_normality(series):

    stat, p = shapiro(series)
    return p > 0.05

def suggest_test(df):

    numeric_cols = df.select_dtypes(include=np.number).columns

    suggestions = {}

    for col in numeric_cols:

        normal = check_normality(df[col])

        if normal:
            suggestions[col] = "建议使用t检验/ANOVA"
        else:
            suggestions[col] = "建议使用Mann-Whitney U检验"

    return suggestions

def descriptive_stats(df):
    return df.describe().to_dict()

def analyze_data(df):

    desc = descriptive_stats(df)
    suggestions = suggest_test(df)

    return {
        "descriptive_statistics": desc,
        "test_suggestions": suggestions
    }