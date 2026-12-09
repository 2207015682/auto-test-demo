from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=800)
    page = browser.new_page()
    page.goto("https://www.bing.com")
    page.wait_for_timeout(1000)

    # === 1.输入文本 ===
    page.locator("input[name='q']").fill("playwright教程")       #清空再输入    bing
    # page.locator("#kw").fill("playwright教程")                         # 清空再输入
    #page.locator("#kw").press_sequentially("abc")  #逐字输入（模拟真人）

    # === 2.点击 ===
    # page.locator("#su").click()                                    百度
    page.keyboard.press("Enter")                                    # bing
    page.wait_for_timeout(2000)

    # === 3.获取文本 ===
    # first_result = page.locator(".result h3").first
    first = page.locator("h2 a").first                              # bing
    # text = first_result.inner_text()
    text = first.inner_text()                                       # bing
    print(f"第一条搜索结果标题: {text}")

    first.click()                                   #点击第一条（可选）  bing
    page.wait_for_timeout(2000)                                    #  bing

    # === 4.获取属性值 ===
    # link =page.locator(".result_text a").first
    # href = link.get_attribute("href")
    # print(f"第一条结果的链接: {href}")

    #  === 5.判断元素是否可见 ===
    # is_visible = page.locator("#kw").is_visible()
    # print(f"搜索是否可见: {is_visible}")

    # === 6.悬停（hover） ===
    #page.locator(".some_menu").hover()             #触发下拉菜单

    # === 7.下拉框选择 ===
    #page.select_option("select#city","beijing")    #按value选
    #page.select_option("select#city",label="北京")  #按显示文字选

    # ===8.复选框/单选框 ===
    #page.locator("#agree").check()                 #勾选
    #page.locator("#agree").uncheck()               #取消勾选
    #page.locator("#radio1").check()                #单选框同理

    # ===9，键盘操作 ===
    # page.keyboard.press("Enter")                    #按回车
    # page.keyboard.press("Contro+A")                 #全选
    # page.keyboard.press("Backspace")                #删除

    # ===10.截图 ===
    page.screenshot(path="day9_result.png",full_page=True)
    print("截图已保存")

    browser.close()