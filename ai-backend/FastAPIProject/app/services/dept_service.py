from app.clients.java_client import JavaClient


class DeptService:

    def __init__(self, java_client: JavaClient):
        self.java_client = java_client

    async def add_dept(self, dept_name: str, token: str):
        dept_data = {
            "name": dept_name
        }
        result = await self.java_client.request(
            method="POST",
            path="/depts",
            token=token,
            json=dept_data,
        )
        return result

    async def delete_dept(self, dept_id: int, token: str):
        result = await self.java_client.request(
            method="DELETE",
            path=f"/depts",
            token=token,
            params={"id": dept_id},
        )
        return result

    async def search_dept(self, dept_name: str, token: str):
        result = await self.java_client.request(
            method="POST",
            path=f"/depts/list_all/{dept_name}",
            token=token,
        )
        return result

    async def update_dept(self, dept_id: int, dept_name: str, token: str):
        dept_data = {
            "id": dept_id,
            "name": dept_name
        }
        result = await self.java_client.request(
            method="PUT",
            path=f"/depts",
            token=token,
            json=dept_data,
        )
        return result

dept_service = DeptService(JavaClient())
