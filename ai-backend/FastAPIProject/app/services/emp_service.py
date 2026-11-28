from app.clients.java_client import JavaClient


class EmpService:

    def __init__(self, java_client: JavaClient):
        self.java_client = java_client

    async def add_emp(self,
                token:str,
                username: str,
                password: str,
                name: str,
                gender: int,
                phone: str,
                job: int|None = None,
                salary: int|None = None,
                image: str|None = None,
                entry_date: str|None = None,
                dept_id: str|None = None,
                emp_id: str|None = None,
                begin: str|None = None,
                end: str|None = None,
                company: str|None = None,
                old_company: str|None = None
                ):
        emp_data = {
            "username": username,
            "password": password,
            "name": name,
            "gender": gender,
            "phone": phone,
            "job": job,
            "salary": salary,
            "image": image,
            "entryDate": entry_date,
            "deptId": dept_id,
            "empId": emp_id,
            "begin": begin,
            "end": end,
            "company": company,
            "oldCompany": old_company
        }
        return await self.java_client.request(
            method="POST",
            path="/emps",
            token=token,
            json=emp_data
        )

    async def search_emp(self,
                   token: str,
                   username: str|None = None,
                   name: str|None = None,
                   gender: int|None = None,
                   phone: str|None = None,
                   job: int | None = None,
                   entry_date: str | None = None,
                   dept_name:str|None = None
                   ):
        emp_data = {
            "username": username,
            "name": name,
            "gender": gender,
            "phone": phone,
            "job": job,
            "entryDate": entry_date,
            "deptName":dept_name
        }
        return await self.java_client.request(
            method="POST",
            token=token,
            path="/emps/list_all",
            json=emp_data
        )

    async def delete_emp(self,
                   token:str,
                   id:int):
        return await self.java_client.request(
            method="DELETE",
            token=token,
            path="/emps",
            params={"ids":id}
        )

    async def update_emp(self,
                   token: str,
                   id:int,
                   username: str|None = None,
                   password: str|None = None,
                   name: str|None = None,
                   gender: int|None = None,
                   phone: str|None = None,
                   job: int | None = None,
                   salary: int | None = None,
                   image: str | None = None,
                   entry_date: str | None = None,
                   dept_id: str | None = None,
                   emp_id: str | None = None,
                   begin: str | None = None,
                   end: str | None = None,
                   company: str | None = None,
                   old_company: str | None = None
                   ):
        emp_data = {
            "id":id,
            "username": username,
            "password": password,
            "name": name,
            "gender": gender,
            "phone": phone,
            "job": job,
            "salary": salary,
            "image": image,
            "entryDate": entry_date,
            "deptId": dept_id,
            "empId": emp_id,
            "begin": begin,
            "end": end,
            "company": company,
            "oldCompany": old_company
        }
        return await self.java_client.request(
            method="PUT",
            path="/emps",
            json=emp_data,
            token=token
        )



emp_service = EmpService(JavaClient())
