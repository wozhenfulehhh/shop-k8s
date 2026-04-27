import re

file_path = r'd:\mall\shop\springboot\src\main\java\com\example\springboot\service\impl\OrdersServiceImpl.java'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

# Replace part 1
old_str_1 = '''        // 1. 未发货直接退款("待发货" 状态下用户点击)
        if ("待发货".equals(dbOrder.getState())) {
            dbOrder.setState("已退款");'''
new_str_1 = '''        // 1. 未发货直接退款("待发货"、"待收货" 状态下用户点击，无需审核直接退钱)
        if ("待发货".equals(dbOrder.getState()) || "待收货".equals(dbOrder.getState()) || "换货待收货".equals(dbOrder.getState())) {
            dbOrder.setState("已退款");'''

# Replace part 3
old_str_3 = '''        // 3. 已发货或待收货状态下申请退款
        else if ("待收货".equals(dbOrder.getState()) || "换货待收货".equals(dbOrder.getState())) {
            dbOrder.setState("申请退款中");
            ordersMapper.updateById(dbOrder);
        }'''
new_str_3 = '''        // 3. (废弃) 已发货或待收货状态下申请退款 (已被合并至上方无需审核)'''

code = code.replace(old_str_1, new_str_1)
code = code.replace(old_str_3, new_str_3)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(code)

print("Java Done")
