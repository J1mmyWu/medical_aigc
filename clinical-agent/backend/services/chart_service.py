import matplotlib.pyplot as plt
import seaborn as sns
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_histogram(df, column):

    path = f"{OUTPUT_DIR}/{column}_hist.png"

    plt.figure(figsize=(6,4))
    sns.histplot(df[column], kde=True)
    plt.title(f"Histogram of {column}")

    plt.savefig(path)
    plt.close()

    return path

def generate_boxplot(df, column):

    path = f"{OUTPUT_DIR}/{column}_box.png"

    plt.figure(figsize=(5,4))
    sns.boxplot(y=df[column])
    plt.title(f"Boxplot of {column}")

    plt.savefig(path)
    plt.close()

    return path

def generate_charts(df):

    chart_paths = []

    numeric_cols = df.select_dtypes(include='number').columns

    for col in numeric_cols:

        chart_paths.append(generate_histogram(df, col))
        chart_paths.append(generate_boxplot(df, col))

    return chart_paths