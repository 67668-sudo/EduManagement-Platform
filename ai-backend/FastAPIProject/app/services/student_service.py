from app.clients.java_client import JavaClient


class StudentService:

    def __init__(self, java_client: JavaClient):
        self.java_client = java_client

    async def add_student(self,
                          token: str,
                          name: str,
                          gender: int,
                          id_card: str,
                          no: str,
                          phone: str,
                          is_college: int,
                          clazz_id: int,
                          degree: int | None = None,
                          address: str | None = None,
                          graduation_date: str | None = None,
                          ):
        student_data = {
            "name": name,
            "gender": gender,
            "idCard": id_card,
            "no": no,
            "phone": phone,
            "isCollege": is_college,
            "degree": degree,
            "clazzId": clazz_id,
            "address": address,
            "graduationDate": graduation_date,
        }

        result = await self.java_client.request(
            method="POST",
            path="/students",
            token=token,
            json=student_data
        )
        return result


    async def delete_student(self,
                             token:str,
                             student_id: int,
                            ):

        result = await self.java_client.request(
            method="DELETE",
            path=f"/students/{student_id}",
            token=token,
        )
        return result

    async def search_student(self,
                             token:str,
                             name: str|None = None,
                             gender: int|None = None,
                             id_card: str|None = None,
                             no: str|None = None,
                             phone: str|None = None,
                             is_college: int|None = None,
                             degree: int | None = None,
                             clazz_id: int | None = None,
                             address: str | None = None,
                             graduation_date: str | None = None,
                             violation_count: int | None = None,
                             violation_score: int | None = None,
                             ):
        student_data = {
            "name": name,
            "gender": gender,
            "idCard": id_card,
            "no": no,
            "phone": phone,
            "isCollege": is_college,
            "degree": degree,
            "clazzId": clazz_id,
            "address": address,
            "graduationDate": graduation_date,
            "violationCount": violation_count,
            "violationScore": violation_score,
        }
        result = await self.java_client.request(
            method="POST",
            path=f"/students/list_all",
            token=token,
            json=student_data
        )
        return result
    async def update_student(self,
                             token:str,
                             student_id: int,
                             name: str,
                             gender: int,
                             id_card: str,
                             no: str,
                             phone: str,
                             is_college: int,
                             clazz_id: int,
                             degree: int | None = None,
                             address: str | None = None,
                             graduation_date: str | None = None,
                             ):
        student_data = {
            "id": student_id,
            "name": name,
            "gender": gender,
            "idCard": id_card,
            "no": no,
            "phone": phone,
            "isCollege": is_college,
            "degree": degree,
            "clazzId": clazz_id,
            "address": address,
            "graduationDate": graduation_date,
        }
        result = await self.java_client.request(
            method="PUT",
            path=f"/students",
            token=token,
            json=student_data
        )
        return result

    async def add_violation(self,
                            token: str,
                            student_id: int,
                            score: int):
        result = await self.java_client.request(
            method="PUT",
            path=f"/students/violation/{student_id}/{score}",
            token=token
        )
        return result


student_service = StudentService(JavaClient())