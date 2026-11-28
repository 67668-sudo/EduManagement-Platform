
from langchain_core.tools import tool
from app.tools.emp_tools import create_emp_search
from app.services.clazz_service import clazz_service


def create_clazz_tools(token: str):

    @tool
    async def add_clazz(
            name: str,
            begin_date: str,
            end_date: str,
            subject: int,
            room: str | None = None,
            master_id: int | None = None
    ):
        """
        新增班级。

        name: 班级名称，必填。
        begin_date: 开课日期，格式 YYYY-MM-DD，必填。
        end_date: 结课日期，格式 YYYY-MM-DD，必填。
        subject: 学科编号，必填。
        room: 教室，选填。
        master_id: 班主任员工ID，选填。
        """

        result = await clazz_service.add_clazz(
            name=name,
            begin_date=begin_date,
            end_date=end_date,
            subject=subject,
            room=room,
            master_id=master_id,
            token=token
        )

        return result

    @tool
    async def delete_clazz(
            clazz_id: int
    ):
        """
        删除班级。
        clazz_id: 班级编号，必填。
        """

        result = await clazz_service.delete_clazz(
            clazz_id=clazz_id,
            token=token
        )
        return result

    @tool
    async def update_clazz(
            id: int,
            clazz_name: str | None = None,
            begin_date: str | None = None,
            end_date: str | None = None,
            subject: int | None = None,
            room: str | None = None,
            master_id: int | None = None
    ):
        """
        修改班级。
        id: 班级编号，必填。
        clazz_name: 班级名称, 选填
        begin_date: 开课日期，格式 YYYY-MM-DD，选填。
        end_date: 结课日期，格式 YYYY-MM-DD，选填。
        subject: 学科编号，选填。
        room: 教室，选填。
        master_id: 班主任员工ID，选填。
        """
        result = await clazz_service.update_clazz(
            id=id,
            clazz_name=clazz_name,
            begin_date=begin_date,
            end_date=end_date,
            subject=subject,
            room=room,
            master_id=master_id,
            token=token
        )
        return result

    search_clazz = create_search_clazz_tool(token)
    search_emp = create_emp_search(token)

    return [add_clazz, delete_clazz, update_clazz, search_clazz, search_emp]

def create_search_clazz_tool(token: str):

    @tool
    async def search_clazz(
            master_name: str | None = None,
            clazz_name: str | None = None,
            subject: int | None = None,
            begin_date: str | None = None,
            end_date: str | None = None,
            clazz_id: int | None = None,
            room: str | None = None
    ):
        """
        查询班级信息。

        至少提供一个查询条件。
        不允许在没有查询条件时查询全部班级。
        """
        print(f"search_clazz: {master_name}, {clazz_name}, {subject}, {begin_date}, {end_date}, {clazz_id}, {room}")
        # 1. 检查是否至少提供了一个有效查询条件
        has_condition = any([
            bool(master_name and master_name.strip()),
            bool(clazz_name and clazz_name.strip()),
            subject is not None and subject != 0,
            bool(begin_date and begin_date.strip()),
            bool(end_date and end_date.strip()),
            clazz_id is not None and clazz_id != 0,
            bool(room and room.strip())
        ])

        # 2. 没有查询条件，直接返回提示
        if not has_condition:
            return "请至少提供一个班级查询条件，例如班级名称、班主任姓名或教室。"

        # 3. 有查询条件，正常调用 Service
        result = await clazz_service.search_clazz(
            token=token,
            master_name=master_name,
            clazz_name=clazz_name,
            subject=subject,
            begin_date=begin_date,
            end_date=end_date,
            clazz_id=clazz_id,
            room=room
        )

        return result


    return search_clazz