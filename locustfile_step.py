from locust import HttpUser,task, between,constant
class StepUser(HttpUser):
    wait_time = between(1, 2)        #比前一天短一点时间，让RPS更容易冲上去
    @task(3)
    def get_json(self):
        """权重最高，主要压这个接口"""
        self.client.get("/json")
    @task(2)
    def post_data(self):
        self.client.post("/post", json={"key": "value","user":"test"})
    @task(1)
    def get_homepage(self):
        self.client.get("/")

class StepLoadUser(HttpUser):
    wait_time = constant(1)        #固定1秒，不随机
    @task
    def get_delay(self):
        """压测延迟接口"""
        self.client.get("/delay/1")


#day16 性能拐点