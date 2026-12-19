#接口层（通用请求封装）只发请求+挂附件
import requests
import allure
from playwright.sync_api import expect
from utils.logger import logger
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
        #请求前：挂请求信息
        req_info = f"{method} {url}\nparams={kwargs.get('params')}\njson={kwargs.get('json')}"
        allure.attach(req_info,"请求信息",allure.attachment_type.TEXT)
        logger.info(f"→请求{method} {url} json={kwargs.get('json')}")

        try:
            resp = self.session.request(method,url,**kwargs)
        except requests.exceptions.Timeout:
        #请求后：挂响应信息
        # body = resp.text
        # allure.attach(body[:3000],"响应体",allure.attachment_type.JSON) \
        #     if body.strip().startswith(("{","[")) \
        #     else allure.attach(body[:3000],"响应体",allure.attachment_type.TEXT)
            logger.error(f"请求超时:{url}")
            allure.attach("请求超时","异常",allure.attachment_type.TEXT)
            raise AssertionError(f"请求超时：{url}")
        except requests.exceptions.ConnectionError as e:
            logger.error(f"连接失败:{url} err={e}")
            allure.attach(str(e),"连接异常",allure.attachment_type.TEXT)
            raise AssertionError(f"连接失败：{url}")
        #状态码不理想也继续挂，让报告看得到
        # resp.raise_for_status()                           #非2xx 直接抛异常

        logger.info(f"← 响应{resp.status_code} {url} ")      #日志
        allure.attach(resp.text[:3000],"响应体",allure.attachment_type.TEXT)
        return resp                                      #把状态码判断权交给用例层的assert_status
