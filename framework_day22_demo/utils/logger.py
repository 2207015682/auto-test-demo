#日志系统
import logging
import os
from datetime import datetime

#确保logs目录存在
os.makedirs("logs",exist_ok=True)
LOG_FILE = f"logs/test_{datetime.now():%Y%m%d}.log"
logger = logging.getLogger("framework")
logger.setLevel(logging.INFO)

#避免重复添加handler(pytest多次导入时)
if not logger.handlers:
    fmt = logging.Formatter(
        "[%(asctime)s]  %(levelname)s %(filename)s:%(lineno)d -  %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    #文件  handler
    fh = logging.FileHandler(LOG_FILE,encoding="utf-8")
    fh.setFormatter(fmt)
    logger.addHandler(fh)
    #控制台 handler
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)