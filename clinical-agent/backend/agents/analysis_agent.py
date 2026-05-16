from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

llm = ChatOpenAI(
    temperature=0,
    model="gpt-4.1"
)

def generate_ai_summary(stats_result):

    prompt = f'''
    你是一名临床统计学专家。

    请根据以下统计结果：

    {stats_result}

    自动生成：

    1. 数据质量评价
    2. 统计方法建议
    3. 是否存在异常值
    4. 是否符合正态分布
    5. 推荐发表图表
    6. SCI论文 Results 部分初稿
    '''

    response = llm([HumanMessage(content=prompt)])

    return response.content