import allure

def assert_status(resp,expect=200):
    """校验 HTTP 状态码，失败时把响应体挂进报告"""
    actual = resp.status_code
    if actual != expect:
        allure.attach(resp.text,"实际响应体",allure.attachment_type.TEXT)
    assert actual == expect,f"状态码不符：期望{expect} 实际{actual}"

def assert_json_field(resp,field,expect=None,exist_only=False):
    """校验响应 JSON 字段：exist_only=True 只校验存在，否则校验值相等"""
    try:
        body = resp.json()
    except ValueError:
        allure.attach(resp.text,"非JSON响应",allure.attachment_type.TEXT)
        raise AssertionError("响应不是合法JSON")
    assert field in body,f"字段缺失：{field},实际字段={list(body.keys())}"
    if not exist_only:
        assert body[field] == expect,f"字段{field}不符：期望{expect} 实际{body[field]}"
    return body

def assert_business_code(resp,code=0,msg=None):
    """校验业务码：{code：0，msg:'ok'}这类结构"""
    body = resp.json()
    assert body.get("code") == code,\
        f"业务code不符：期望{code} 实际{body.get('code')},msg={body.get('msg')}"
    if msg is not None:
        assert body.get("msg") ==  msg,f"业务msg不符：期望{msg} 实际{body.get('msg')}"
    return body


# _soft_errors = []
# def soft_check(condition,msg):
#     """软断言：失败不中断，攒到最后一起报"""
#     if not condition:
#         _soft_errors.append(msg)
#
# def raise_soft_errors():
#     if _soft_errors:
#         msgs = "\n".join(_soft_errors)
#         _soft_errors.clear()
#         raise AssertionError(f"软断言失败：\n{msgs}")
