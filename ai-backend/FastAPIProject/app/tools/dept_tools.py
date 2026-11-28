from langchain_core.tools import tool
from app.services.dept_service import dept_service

def create_dept_tools(token:str):

    @tool
    async def add_dept(dept_name: str):
        """
        新增部门
        - dept_name: 部门名称
        """
        result = await dept_service.add_dept(dept_name, token)

        return result

    @tool
    async def delete_dept(dept_id: int):
        """
        删除部门
        - dept_id: 部门ID
        """
        result = await dept_service.delete_dept(dept_id, token)

        return result


    @tool
    async def update_dept(dept_id: int, dept_name: str):
        """
        修改部门
        - dept_id: 部门ID
        - dept_name: 部门名称
        """
        result = await dept_service.update_dept(dept_id, dept_name, token)

        return result

    @tool
    async def search_dept(dept_name: str):
        """
        查找部门。
        dept_name: 部门名称，必填。
        """

        if not dept_name or not dept_name.strip():
            return "请提供需要查询的部门名称。"

        result = await dept_service.search_dept(dept_name, token)

        return result

    return [add_dept, delete_dept, update_dept, search_dept]
