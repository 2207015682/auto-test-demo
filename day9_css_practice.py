from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=800)
    page = browser.new_page()
    page.goto("https://www.baidu.com")
    page.wait_for_timeout(1000)
    # === CSS 选择器写法大全 ===
    #① 按 ID定位（最常用、最稳）
    kw = page.locator("#kw")
    print(f"①ID定位:找到{kw.count()}个元素")            #locator().count()是查页面上有几个匹配的元素

    # ② 按 class定位（.class名）
    btn = page.locator(".s_btn")                      #百度搜索按钮的class
    print(f"②class定位:找到{btn.count()}个元素")

    # ③ 按 标签名定位
    inputs = page.locator("input")
    print(f"③标签定位:页面有{inputs.count()}个input")

    # ④ 按 属性定位（属性=值）
    by_name = page.locator("[name='wd']")             #按name属性
    print(f"④属性定位:找到{by_name.count()}个元素")

    # ⑤ 按 组合定位:标签+class
    btn2 = page.locator("input.s_btn")
    print(f"⑤组合定位:找到{btn2.count()}个元素")

    # ⑥ 按 层级定位:父元素  子元素
    form_input = page.locator("form#form input")      #form里所有的input
    print(f"⑥层级定位:form下有{form_input.count()}个input")

    browser.close()
    print("CSS选择器完成")



    # === XPath 选择器写法 ===
    #③ 模糊匹配（contains） 动态ID场景很有用
    page.locator("//input[contains(@class,'s_btn')]") #class包含s_btn

    #② 按文本找（超好用，找“百度一下”这个按钮） 动态ID场景很有用
    page.locator("//input[@value='百度一下']")

    #① 相对路径+属性（最常用）
    page.locator("//input[@id='kw']")                 #id属性
    page.locator("//input[@name='wd']")               #name属性
    page.locator("//button[@class='s_btn']")          #class属性

    #④ 绝对路径（不推荐，太脆）
    page.locator("/html/body/div/form/input")