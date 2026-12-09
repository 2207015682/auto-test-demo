from locust import HttpUser, task,between
import random

class ParamUser(HttpUser):
    wait_time = between(1,2)
    #类级别的共享数据池（所有用户共用）
    user_ids = list(range(1,101))                 #100个用户id        (类变量做数据池)
    products = ["手机","电脑","耳机","平板","手表"]
    def on_start(self):
        """每个用户启动时，从一个池子里取一个专属id"""
        #用self保存，这个用户生命周期内不变
        self.user_id = random.choice(self.user_ids)                     #（实例变量存身份）
        self.username = f"user_{self.user_id}"
        #用专属用户名登录
        with self.client.post("/login",
                              json={"user":self.username,"pwd":"123"},
                              catch_response=True) as resp:
            if resp.status_code == 200:
                self.token = resp.json().get("token")
                resp.success()
            else:
                resp.failure(f"login failed for {self.username}")
    @task(3)
    def browse_profile(self):
        """浏览个人中心（带token）"""
        headers = {"Authorization":f"Bearer {self.token}"}
        self.client.get("/profile",headers=headers,name="GET /profile(auth)")
    @task(2)
    def create_order(self):
        """下单（动态参数：不同用户、不同商品、不同金额）"""
        headers = {"Authorization":f"Bearer {self.token}"}
        payload = {
            "user_id": self.user_id,
            "product":random.choice(self.products),                            #（动态请求体）
            "amount":random.randint(10,999)                               #（动态请求体）
        }
        with self.client.post("/order",headers=headers,json=payload,
                         name="POST /order(dynamic)",                          #（name参数:合并统计，避免参数不同导致报告碎片化）
                         catch_response=True) as resp:
            if resp.status_code == 200:
                body = resp.json()
                if body.get("status") == "success":
                    resp.success()
                else:
                    resp.failure(f"order failed:{body}")
            else:
                resp.failure(f"HTTP{resp.status_code}")


#参数化动态数据