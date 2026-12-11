#业务接口
from api.http_client import HttpClient
class UserApi:
    def __init__(self):
        self.client = HttpClient()
    def login(self,user,pwd):
        return self.client.post("/post",json={"user":user,"pwd":pwd})
    def get_headers(self):
        return self.client.get("/headers")
    def get_json(self):                           #新增封装/json的方法
        return self.client.get("/json")