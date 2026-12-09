from locust import HttpUser, task,between
import random

class StepUser(HttpUser):
    wait_time = between(1,2)
    token = None                 #类属性，用于保存登录态

    def on_start(self):
        """用户启动执行：模拟登录，获取token"""
        with self.client.post("/login",json={"user":"test","pwd":"123"},
                              catch_response=True) as resp:
            if resp.status_code == 200:
                self.token = resp.json().get("token")
                resp.success()
            else:
                resp.failure("login failed")

    @task(3)
    def get_profile(self):
        """业务接口：携带token"""
        if not self.token:
            return
        headers = {"Authorization": f"Bearer{self.token}"}
        self.client.get("/profile",headers=headers,name="GET /profile (auth)")

    @task(1)
    def get_login_check(self):
        """可选：偶尔重新登录（模拟刷新态）"""
        self.client.post("/login",json={"user":"test","pwd":"123"},name="POST /login")


#关联压测脚本