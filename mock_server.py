from flask import Flask,jsonify,request
app = Flask(__name__)

#模拟登录接口
@app.route('/login',methods=['POST'])
def login():
    #简单校验，实际可解析用户名密码
    return jsonify({"token":"mock_token_12345","msg":"login success"}),200
#模拟业务接口（需校验token）
@app.route('/profile',methods=['GET'])
def profile():
    auth = request.headers.get('Authorization')
    if not auth or "mock_token" not in auth:
        return jsonify({"msg":"unauthorized"}),401
    return jsonify({"data":"business data","status":"ok"}),200
if __name__ == '__main__':
    app.run(host='127.0.0.1',port=5000, debug=True, threaded=True)


#启动本地Mock服务（避免429）