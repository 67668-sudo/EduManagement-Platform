from langchain_core.tools import tool
from app.services.student_service import student_service
from app.tools.clazz_tools import create_search_clazz_tool
def create_student_tools(token:str):
    # 创建班级搜索工具
    search_clazz = create_search_clazz_tool(token)

    @tool
    async def add_student(
            name:str,
            gender:int,
            id_card: str,
            no:str,
            phone:str,
            is_college: int,
            clazz_id: int,
            degree:int|None = None,
            address:str|None = None,
            graduation_date:str|None = None,
    ):
        """
        新增学生

        - name: 学生姓名，必填
        - gender: 性别，必填。 1：男， 2：女
        - id_card: 身份证号，必填
        - no: 学号，必填
        - phone: 电话，必填
        - is_college: 是否院校学生，必填。 1：是  0：否
        - clazz_id: 班级ID，必填
        - degree: 学历，选填 (1:初中 2:高中 3:大专 4:本科 5:硕士 6:博士)
        - address: 地址，选填
        - graduation_date: 毕业日期，选填
        """
        print("开始使用add_student工具")
        result = await student_service.add_student(
            token=token,
            name=name,
            gender=gender,
            id_card=id_card,
            no=no,
            phone=phone,
            is_college=is_college,
            degree=degree,
            clazz_id=clazz_id,
            address=address,
            graduation_date=graduation_date,
        )
        return result

    @tool
    async def delete_student(
            student_id:int,
    ):
        """
        删除学生
        - student_id: 学生ID，必填
        """

        result = await student_service.delete_student(
            token=token,
            student_id=student_id,
        )
        return result

    @tool
    async def search_student(
            name:str|None = None,
            gender:int|None = None,
            id_card: str|None = None,
            no:str|None = None,
            phone:str|None = None,
            is_college: int|None = None,
            degree:int|None = None,
            clazz_id:int|None = None,
            address:str|None = None,
            graduation_date:str|None = None,
            violation_count:int|None = None,
            violation_score:int|None = None,
    ):
        """
        查询学生
        - name: 学生姓名，选填
        - gender: 性别，选填。 1：男， 2：女
        - id_card: 身份证号，选填
        - no: 学号，选填
        - phone: 电话，选填
        - is_college: 是否院校学生，选填。 1：是  0：否
        - degree: 学历，选填 (1:初中 2:高中 3:大专 4:本科 5:硕士 6:博士)
        - clazz_id: 班级ID，选填
        - address: 地址，选填
        - graduation_date: 毕业日期，选填
        - violation_count: 违纪次数，选填
        - violation_score: 违纪分数，选填
        """
        # 字符串类型的查询条件
        string_conditions = [
            name,
            id_card,
            no,
            phone,
            address,
            graduation_date
        ]

        # 数字类型的查询条件
        numeric_conditions = [
            gender,
            is_college,
            degree,
            clazz_id,
            violation_count,
            violation_score
        ]

        has_condition = (
                any(v is not None and v.strip() for v in string_conditions)
                or any(v is not None for v in numeric_conditions)
        )

        if not has_condition:
            return "请至少提供一个学生查询条件。"

        result = await student_service.search_student(
            token=token,
            name=name,
            gender=gender,
            id_card=id_card,
            no=no,
            phone=phone,
            is_college=is_college,
            degree=degree,
            clazz_id=clazz_id,
            address=address,
            graduation_date=graduation_date,
            violation_count=violation_count,
            violation_score=violation_score,
        )
        return result

    @tool
    async def update_student(
            student_id:int,
            name:str,
            gender:int,
            id_card: str,
            no:str,
            phone:str,
            is_college: int,
            clazz_id: int,
            degree:int|None = None,
            address:str|None = None,
            graduation_date:str|None = None,
    ):
        """
        更新学生
        - student_id: 学生ID，必填
        - name: 学生姓名，必填
        - gender: 性别，必填。 1：男， 2：女
        - id_card: 身份证号，必填
        - no: 学号，必填
        - phone: 电话，必填
        - clazz_id: 班级ID，必填
        - is_college: 是否院校学生，必填。 1：是  0：否
        - degree: 学历，选填 (1:初中 2:高中 3:大专 4:本科 5:硕士 6:博士)
        - address: 地址，选填
        - graduation_date: 毕业日期，选填
        """
        result = await student_service.update_student(
            token=token,
            student_id=student_id,
            name=name,
            gender=gender,
            id_card=id_card,
            no=no,
            phone=phone,
            is_college=is_college,
            clazz_id=clazz_id,
            degree=degree,
            address=address,
            graduation_date=graduation_date,
        )
        return result

    @tool
    async def add_violation(
            student_id:int,
            score:int,
    ):
        """
        添加违纪记录
        - student_id: 学生ID，必填
        - score: 违纪分数，必填
        """
        result = await student_service.add_violation(
            token=token,
            student_id=student_id,
            score=score,
        )
        return result

    return [add_student, search_clazz,delete_student, search_student, update_student, add_violation]
