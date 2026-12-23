# 接口自动化测试框架

> 基于 pytest + requests 的接口自动化框架，支持多环境切换、数据驱动、
> Allure 失败附件与 GitHub Actions 持续集成，push 即触发双环境回归。

## ✨ 能力一览

- **三层分离**：API 层封装接口、用例层只写业务、公共层放配置与工具，接口改动收敛在一处
- **登录态复用**：conftest session 级 fixture，整套回归 3min → 40s
- **数据驱动**：用例逻辑与测试数据解耦，新增用例只改 JSON、不动代码
- **失败即定位**：pytest 钩子把请求/响应自动挂到 Allure 报告，不用翻日志
- **多环境零改动**：`ENV=dev/test` 切换配置，无 if-else 分支
- **CI/CD**：GitHub Actions matrix 并行跑 dev/test，报告与日志 artifact 保留 7 天

## 🛠 技术栈

Python 3.11 · pytest · requests · allure-pytest · GitHub Actions

## 📁 项目结构

    framework_day22_demo/
    ├── api/              # 接口封装层
    ├── testcases/        # 用例层
    ├── data/             # 测试数据（JSON）
    ├── config/           # 多环境配置
    ├── utils/            # 断言封装 / 日志 / 通用工具
    ├── conftest.py       # 全局 fixture 与 pytest 钩子
    └── requirements.txt

##  快速开始

    pip install -r requirements.txt
    set ENV=test                                   # Windows
    python -m pytest testcases -v --alluredir=allure-results
    allure serve allure-results

##  CI/CD
![allure-report-pass.png](allure-report-pass.png)
push 到 master 自动触发 `.github/workflows/framework_day27_test.yml`：
matrix 策略并行执行 dev / test 两套环境，Allure 原始数据与运行日志
作为 artifact 归档 7 天，任一环境失败不影响另一环境执行。

##  设计说明

- **为什么分层**：早期把请求直接写在用例里，接口改一个字段名要动十几个文件；分层后改动收敛在 API 层。
- **为什么用 session 级 fixture**：登录鉴权只需执行一次，后续用例共用 token，回归耗时从 3 分钟降到 40 秒。
- **为什么依赖收敛**：CI 干净环境曾暴露请求层误引入 playwright 导致收集失败，此后 requirements 只保留直接依赖。