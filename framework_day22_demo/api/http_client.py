#接口层（通用请求封装）
import requests
from config.config import BASE_URL,TIMEOUT

class HttpClient:
    def __init__(self):
        self.session = requests.Session()     #会话自动带cookie
    def get(self,path,**kwargs):
        return self._req("GET",path,**kwargs)
    def post(self,path,**kwargs):
        return self._req("POST",path,**kwargs)
    def _req(self,method,path,**kwargs):
        url=BASE_URL+path
        kwargs.setdefault("timeout",TIMEOUT)
        resp = self.session.request(method,url,**kwargs)
        resp.raise_for_status()                           #非2xx 直接抛异常
        return resp
