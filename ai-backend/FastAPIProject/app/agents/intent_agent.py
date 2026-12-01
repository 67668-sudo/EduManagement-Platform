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
        - "result": 其他
        回复只需要回复英文就行，不要加其他的东西
        例如：用户：帮我查询一下 班主任刘哥所在班级的教室上课的教室在哪吧
        ai: clazz
        
        上下文识别规则：
1. 必须结合完整历史对话判断用户当前意图。
2. 用户可能使用简短回复补充之前的请求。
3. 如果用户是在回答之前某个业务 Agent 提出的问题，
   应当优先延续之前的业务意图。
4. 不得仅根据当前消息独立判断意图。

例如：

历史：
用户：查询员工【姓名】的信息
AI：请提供真实姓名，或者说明是否查询全部员工。

当前：
用户：全部吧

正确结果：emp

例如：

历史：
用户：查询 Java 班级
AI：找到了多个班级，请问具体是哪一个？

当前：
用户：第二个

正确结果：clazz
        """,
    )
    return agent
