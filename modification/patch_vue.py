import re

file_path = r'd:\mall\shop\vue\src\views\front\Orders.vue'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

# Using regex to find the cancelOrder
pattern = r"const messageStr = row\.state === '待发货' \? '取消成功，已自动原路退款' \: '已提交取消订单申请，请等待管理员处理';"
replacement = r"const messageStr = (row.state === '待发货' || row.state === '待收货' || row.state === '换货待收货') ? '取消成功，已自动原路退款' : '已提交退换申请，请等待管理员处理';"

# Update comment
patternComment = r"// 由于后端待发货是直接退款，待收货是变成申请退款中（这里后台管理只需要按钮响应批准）"
replaceComment = r"// 修改：恢复未发货与待收货取消订单无需审核，直接原路退款的逻辑"

new_code = re.sub(pattern, replacement, code)
new_code = re.sub(patternComment, replaceComment, new_code)

if new_code != code:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_code)
    print("Vue Done")
else:
    print("Vue NotFound")
    print(pattern)
