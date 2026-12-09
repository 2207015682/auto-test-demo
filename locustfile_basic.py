from locust import HttpUser, task, between
class BasicUser(HttpUser):
    #每个虚拟用户等到1-3秒再发下一个请求（模拟思考时间）
    wait_time = between(1, 3)
    @task
    def get_homepage(self):
        """压测：访问首页"""
        self.client.get("/")

    @task(3)      #权重=3，表示这个接口被调用的概率是get_homepage的3倍
    def get_json(self):
        """压测：访问JSON接口"""
        self.client.get("/json")

    @task(2)
    def post_data(self):
        """压测：POST请求"""
        self.client.post("/post", json={"key": "value","user":"test"})


#day15 压测脚本