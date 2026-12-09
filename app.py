from flask import Flask,request,jsonify                                       #最小本地服务（Flask）
import sqlite3

app = Flask(__name__)
DB = "day13_test.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS orders (
         order_no TEXT PRIMARY KEY,amount INTEGER,status TEXT)''')
    conn.commit()
    conn.close()
init_db()

@app.post("/login")
def login():
    data = request.json
    if data.get("user") == "tester" and data.get("pwd") == "123456":
        return jsonify({"token":"fake-token-abc"})
    return jsonify({"msg":"bad credentials"}),401
@app.post("/orders")
def create_order():
    token = request.headers.get("Authorization","")
    if token !="Bearer fake-token-abc":
        return jsonify({"msg":"unauthorized"}),401
    d = request.json
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO orders VALUES(?,?,?)",
              (d["order_no"],d["amount"],"paid"))
    conn.commit()
    conn.close()
    return jsonify({"ok":True})
@app.get("/orders/<no>")
def get_order(no):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM orders WHERE order_no=?",(no,))
    r = c.fetchone()
    conn.close()
    if not r:
        return jsonify({"msg":"not found"}),404
    return jsonify({"order_no":r[0],"amount":r[1],"status":r[2]})
@app.get("/page")
def page():
    return """<!doctype html><html><body>
    <form id="f">
       <input id="no" placeholder="订单号"><input id="amt" placeholder="金额">
       <button type="button" id="btn">提交</button>
    </form><div id="list"></div>
    <script>
    document.getElementById("btn").addEventListener("click",async function(e) {
         e.preventDefault();
         const no=document.getElementById("no").value;
         const amt=Number(document.getElementById("amt").value);
         try{
           const res=await fetch("/orders",{method:"POST",
             headers:{"Content-Type":"application/json","Authorization":"Bearer fake-token-abc"},
             body:JSON.stringify({order_no:no,amount:amt})
           });
           const data = await res.json();
           if(!res.ok || !data.ok)throw new Error(JSON.stringify(data));
           document.getElementById("list").innerText = "OK*"+no;
         }catch(err){
          document.getElementById("list").innerText = "ERR:"+err.message;
          console.error(err);
         }
    });
    </script></body></html>"""
if __name__ == "__main__":
    app.run(port=5000)

#7 day13 本地Flask服务（UI自动化）