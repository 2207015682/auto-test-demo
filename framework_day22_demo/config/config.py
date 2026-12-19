#配置层(多环境)
import os
from dotenv import load_dotenv
load_dotenv()                      #自动读项目根 .env

#从环境变量读ENV，默认test
ENV = os.getenv("ENV","test").lower()
#各环境配置表
ENV_CONFIG = {
    "dev":{
        "BASE_URL" : "https://httpbin.org",
        "TIMEOUT" : 10,
    },
    "test":{
         "BASE_URL" : "https://httpbin.org",
         "TIMEOUT" : 10,
    },
    "prod":{
        "BASE_URL" : "https://httpbin.org",       #真实项目换成生产域名
        "TIMEOUT" : 15,
    },
}

#当前生效配置
BASE_URL = ENV_CONFIG[ENV]["BASE_URL"]
TIMEOUT = ENV_CONFIG[ENV]["TIMEOUT"]
#非预期ENV兜底
if ENV not in ENV_CONFIG:
    raise ValueError(f"不支持的环境 ENV={ENV},可选:{list(ENV_CONFIG.keys())}")

