from playwright.sync_api import expect                #expect 自带重试等待（适合页面动态加载）:等元素

# === 1.常用断言写法 ===
# 元素可见
expect(page.locator("h1")).to_be_visible()

#文本包含
expect(page.locator(".result h3").first).to_contain_text("Playwright")

#文本完全相等
expect(page.locator("#title")).to_have_text("软件教程")

#输入框的值
expect(page.locator("input=[name='q']")).to_have_value("playwright教程")

#元素数量
expect(page.locator(".result h3")).to_have_count(10)

#URL 校验
expect(page).to_have_url("https://www.bing.com/search*")


# === 1.普通assert（配合pytest） ===                                #assert 立即判断（适合取值后再做逻辑校验）:验逻辑
title = page.locator("h2 a").first.inner_text()
assert "Playwright" in title,f"标题不含关键字，实际为:{title}"



