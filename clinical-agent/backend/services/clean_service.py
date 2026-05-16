import numpy as np

def remove_duplicates(df):
    return df.drop_duplicates()

def fill_missing_values(df):

    for col in df.columns:

        if df[col].dtype == 'object':
            df[col] = df[col].fillna(df[col].mode()[0])

        else:
            df[col] = df[col].fillna(df[col].mean())

    return df

def detect_outliers(df):

    outlier_report = {}

    numeric_cols = df.select_dtypes(include=np.number).columns

    for col in numeric_cols:

        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        outliers = df[(df[col] < lower) | (df[col] > upper)]

        outlier_report[col] = len(outliers)

    return outlier_report

def clean_data(df):

    df = remove_duplicates(df)
    df = fill_missing_values(df)

    outliers = detect_outliers(df)

    print("异常值报告:", outliers)

    return df