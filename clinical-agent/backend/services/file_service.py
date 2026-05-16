import pandas as pd
from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang='en')

def load_excel(path):
    return pd.read_excel(path)

def load_csv(path):
    return pd.read_csv(path)

def load_image(path):

    result = ocr.ocr(path, cls=True)
    texts = []

    for line in result:
        for item in line:
            texts.append(item[1][0])

    df = pd.DataFrame(texts, columns=['OCR_Result'])
    return df

def load_data(path):

    if path.endswith('.xlsx'):
        return load_excel(path)

    elif path.endswith('.csv'):
        return load_csv(path)

    elif path.endswith(('.png', '.jpg', '.jpeg')):
        return load_image(path)

    else:
        raise ValueError("不支持的文件格式")