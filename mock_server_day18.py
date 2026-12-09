from flask import Flask,jsonify,request
app = Flask(__name__)

#模拟登录接口
@app.route('/login',methods=['POST'])
def login():
    data = request.get_json()
    #简单校验，实际可解析用户名密码
    return jsonify({"token":f"token_{data.get('user','unknown')}","msg":"ok"}),200
#模拟业务接口（需校验token）
@app.route('/profile',methods=['GET'])
def profile():
    auth = request.headers.get('Authorization')
    if not auth:
        return jsonify({"msg":"unauthorized"}),401
    return jsonify({"data":"business data"}),200
@app.route('/order',methods=['POST'])                           #新增
def create_order():
    auth = request.headers.get('Authorization')
    if not auth:
        return jsonify({"msg":"unauthorized"}),401
    data = request.get_json()
    return jsonify({
        "order_id":random.randint(10000,99999),
        "user_id":data.get("user_id"),
        "product":data.get("product"),
        "amount":data.get("amount"),
        "status":"success"
    }),200

import random                                                 #放底部 避免循环导入

if __name__ == '__main__':
    app.run(host='127.0.0.1',port=5000, debug=True, threaded=True)