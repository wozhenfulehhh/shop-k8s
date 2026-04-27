import re

file_path = r'd:\mall\shop\springboot\src\main\java\com\example\springboot\service\impl\OrdersServiceImpl.java'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

old_str_1 = '''        // 1. 未发货直接退款 ("待发货" 状态下用户点击)
        if ("待发货".equals(dbOrder.getState())) {'''
new_str_1 = '''        // 1. 未发货/待收货直接退款 ("待发货"、"待收货" 状态下用户点击，无需审核直接退款)
        if ("待发货".equals(dbOrder.getState()) || "待收货".equals(dbOrder.getState()) || "换货待收货".equals(dbOrder.getState())) {'''

if old_str_1 in code:
    code = code.replace(old_str_1, new_str_1)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(code)
    print("Java Done")
else:
    print("Java NotFound")

