# Clinical Research Data Agent

临床科研数据整理 Agent

## 功能

- Excel/CSV 上传
- 实验截图 OCR
- 数据清洗
- 异常值检测
- 统计分析建议
- 自动图表生成
- AI 报告生成

## 启动方式

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```