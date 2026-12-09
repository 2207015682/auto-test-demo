from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     #启动浏览器（headless=False 表示你能看到浏览器窗口）
#     browser = p.chromium.launch(headless=False,slow_mo=1000)
#     #打开一个新页面
#     page = browser.new_page()
#     #访问百度
#     page.goto("https://www.baidu.com")
#     #打印页面标题
#     print(f"页面标题:{page.title()}")
#     #关闭浏览器
#     browser.close()
# print("UI自动化脚本执行完成")

with sync_playwright() as p:                                            #sync_playwright() 启动playwright引擎
    #启动浏览器（headless=False 表示你能看到浏览器窗口）
    browser = p.chromium.launch(headless=False,slow_mo=1000)            #p.chromium.launch（） 启动浏览器实例
    #打开一个新页面
    page = browser.new_page()                                          #browser.new_page() 打开新标签页

    #访问bing
    page.goto("https://www.bing.com")                                  #page.goto（url） 访问网址

    #缓冲1秒，防广告/动画
    page.wait_for_timeout(1000)

    #bing搜索框稳定
    page.fill("input[name='q']","软件")                   #page.fill（select,text） 找到输入框并填入内容
    page.keyboard.press("Enter")

    # #定位元素（不要求可见），直接点击聚焦
    # kw = page.locator("#kw")
    # kw.click(force=True)         #强制点击隐藏/遮挡元素
    #
    # #键盘输入（绕过fill的可见性校验）
    # page.keyboard.type("软件")
    #
    # #点击搜索（同样强制）
    # page.locator("#su").click(force=True)



    # #显示等待搜索框可见
    # page.wait_for_selector("#kw",state="visible",timeout=10000)
    # page.goto("https://www.baidu.com")
    # #定位搜索框并输入
    # page.fill("#kw","软件")                                              #kw、#su---CSS选择器,定位元素的方式
    # #点击“百度一下”按钮
    # page.click("#su")                                                   #page.click（select） 找到元素并点击

    #等待结果加载
    page.wait_for_timeout(2000)

    # #获取搜索结果数量（简单校验）j
    # results = page.locator(".result"),count()
    # print(f"搜索到 {results} 条结果"

    #截图留念
    page.screenshot(path="bing_search.png")                             #page.screenshot 截图
    print("bing搜索完成，截图已保存")

    #关闭浏览器
    browser.close()