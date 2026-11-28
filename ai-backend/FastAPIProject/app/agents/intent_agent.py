from langchain.agents import create_agent


def create_intent_agent(model):
    agent = create_agent(
        model=model,
        tools=[],
        system_prompt="""
        你是一个意图识别助手。
        根据用户的请求去判断用户的请求并返回。可选的请求包括：
        - "clazz": 班级信息
        - "student": 学生信息
        - "dept": 部门信息
        - "emp": 员工信息
        - "other": 其他
        回复只需要回复英文就行，不要加其他的东西
        例如：用户：帮我查询一下 班主任刘哥所在班级的教室上课的教室在哪吧
        ai: clazz
        """,
    )
    return agent
