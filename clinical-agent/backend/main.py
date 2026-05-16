from fastapi import FastAPI, UploadFile, File
from services.file_service import load_data
from services.clean_service import clean_data
from services.stats_service import analyze_data
from services.chart_service import generate_charts

import shutil
import os

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    df = load_data(file_path)
    cleaned_df = clean_data(df)

    stats_result = analyze_data(cleaned_df)
    chart_paths = generate_charts(cleaned_df)

    return {
        "message": "分析完成",
        "shape": cleaned_df.shape,
        "stats": stats_result,
        "charts": chart_paths
    }