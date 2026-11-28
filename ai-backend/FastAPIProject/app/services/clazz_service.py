from app.clients.java_client import JavaClient


class ClazzService:

    def __init__(self, java_client: JavaClient):
        self.java_client = java_client

    async def add_clazz(
            self,
            name: str,
            begin_date: str,
            end_date: str,
            subject: int,
            token: str,
            room: str | None = None,
            master_id: int | None = None
    ):
        print("Adding clazz...")
        # 将 Python 参数转换成 Java Clazz 实体对应的字段
        clazz_data = {
            "name": name,
            "beginDate": begin_date,
            "endDate": end_date,
            "subject": subject,
            "room": room,
            "masterId": master_id
        }

        # 调用 Java 新增班级接口
        result = await self.java_client.request(
            method="POST",
            path="/clazzs",
            token=token,
            json=clazz_data
        )

        return result

    async def delete_clazz(self, clazz_id: int, token: str):
        print("Deleting clazz...")

        return await self.java_client.request(
            method="DELETE",
            path=f"/clazzs/{clazz_id}",
            token=token,
        )

    async def update_clazz(
            self,
            token: str,
            id: int,
            clazz_name: str | None = None,
            begin_date: str | None = None,
            end_date: str | None = None,
            subject: int | None = None,
            room: str | None = None,
            master_id: int | None = None
    ):
        print("Updating clazz...")

        return await self.java_client.request(
            method="PUT",
            path=f"/clazzs",
            token=token,
            json={
                "id": id,
                "name": clazz_name,
                "beginDate": begin_date,
                "endDate": end_date,
                "subject": subject,
                "room": room,
                "masterId": master_id
            }
        )

    async def search_clazz(
            self,
            token: str,
            master_name: str | None = None,
            clazz_name: str | None = None,
            subject: int | None = None,
            begin_date: str | None = None,
            end_date: str | None = None,
            clazz_id: int | None = None,
            room: str | None = None,
    ):
        print("Searching clazz...")
        clazz_data = {
            "name": clazz_name,
            "subject": subject,
            "beginDate": begin_date,
            "endDate": end_date,
            "id": clazz_id,
            "masterName": master_name,
            "room": room
        }

        return await self.java_client.request(
            method="POST",
            path="/clazzs/list_all",
            token=token,
            json=clazz_data
        )
# 创建 Service 实例
clazz_service = ClazzService(JavaClient())
