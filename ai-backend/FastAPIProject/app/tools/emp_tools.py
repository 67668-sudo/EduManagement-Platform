from langchain_core.tools import tool
from app.services.emp_service import emp_service


def create_emp_search(token:str):
    @tool
    async def search_emp(username: str | None = None,
                         name: str | None = None,
                         gender: int | None = None,
                         phone: str | None = None,
                         job: int | None = None,

                         entry_date: str | None = None,
                         dept_name: str | None = None):
        """
                        查询员工
                        - username: 员工账号，选填
                        - name: 员工姓名，选填
                        - gender: 员工性别，选填
                        - phone: 员工电话，选填
                        - job: 员工职位，选填
                        - entry_date: 员工入职日期，格式 YYYY-MM-DD，选填
                        - dept_name:部门名称，选填
                        """

        result = await emp_service.search_emp(token=token,
                                              username=username,
                                              name=name,
                                              gender=gender,
                                              phone=phone,
                                              job=job,
                                              entry_date=entry_date,
                                              dept_name=dept_name)
        return result
    return search_emp

def create_emp_tools(token:str):

    @tool
    async def add_emp(username: str,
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
                      old_company: str|None = None,
                      ):
        """
        添加员工
        - username: 员工账号，必填
        - password: 员工密码，必填
        - name: 员工姓名，必填
        - gender: 员工性别，必填
        - phone: 员工电话，必填
        - job: 员工职位，选填
        - salary: 员工薪水，选填
        - image: 员工图片，选填
        - entry_date: 员工入职日期，格式 YYYY-MM-DD，选填
        - dept_id: 员工部门ID，选填

        - emp_id: 员工编号，选填
        - begin: 员工开始时间，格式 YYYY-MM-DD，选填
        - end: 员工结束时间，格式 YYYY-MM-DD，选填
        - company: 员工旧公司，选填
        - old_company: 员工旧公司，选填
        """
        result = await emp_service.add_emp(
            token=token,
            username=username,
            password=password,
            name=name,
            gender=gender,
            phone=phone,
            job=job,
            salary=salary,
            image=image,
            entry_date=entry_date,
            dept_id=dept_id,
            emp_id=emp_id,
            begin=begin,
            end=end,
            company=company,
            old_company=old_company
        )
        return result


    @tool
    async def delete_emp(id:int):
        """
        删除员工
        -id: 员工主键id
        """

        result = await emp_service.delete_emp(token,id)

        return result

    @tool
    async def update_emp(id:int,
                         username: str|None = None,
                         password:str|None = None,
                         name: str|None = None,
                         gender: int|None = None,
                         phone: str|None = None,
                         job: int|None = None,
                         salary: int|None = None,
                         image: str|None = None,
                         entry_date: str|None = None,
                         dept_id: str|None = None,

                         emp_id: str|None = None,
                         begin: str|None = None,
                         end: str|None = None,
                         company: str|None = None,
                         old_company: str|None = None):
        """
                                修改员工信息
                                - id:主键，必选
                                - username: 员工账号，选填
                                - password: 密码，选填
                                - name: 员工姓名，选填
                                - gender: 员工性别，选填
                                - phone: 员工电话，选填
                                - job: 员工职位，选填
                                - salary: 员工薪水，选填
                                - image: 员工图片，选填
                                - entry_date: 员工入职日期，格式 YYYY-MM-DD，选填
                                - dept_id: 员工部门ID，选填

                                - emp_id: 员工编号，选填
                                - begin: 员工开始时间，格式 YYYY-MM-DD，选填
                                - end: 员工结束时间，格式 YYYY-MM-DD，选填
                                - company: 员工旧公司，选填
                                - old_company: 员工旧公司，选填
                                """
        result = await emp_service.update_emp(token = token,
                                           id = id,
                                           username = username,
                                           password = password,
                                           name = name,
                                           gender = gender,
                                           phone = phone,
                                           job = job,
                                           salary = salary,
                                           image = image,
                                           entry_date = entry_date,
                                           dept_id = dept_id,
                                           emp_id = emp_id,
                                           begin = begin,
                                           end = end,
                                           company = company,
                                           old_company = old_company)
        return result

    search_emp = create_emp_search(token)

    return [add_emp,search_emp,delete_emp,update_emp]
