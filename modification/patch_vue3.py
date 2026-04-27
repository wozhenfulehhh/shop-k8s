import re

file_path = r'd:\mall\shop\vue\src\views\front\Orders.vue'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

patternComment = r"// 由于后端待发货是直接退款，待收货是变成申请退款中（这里后台管理只需要按钮响应批准）"
replaceComment = r"// 修改：恢复未发货与待收货取消订单无需审核，直接原路退款的逻辑"

new_code = re.sub(patternComment, replaceComment, code)

if new_code != code:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_code)
    print("Vue Comment Done")
else:
    print("Vue Comment NotFound")
