file_path = r'd:\mall\shop\springboot\src\main\java\com\example\springboot\service\impl\OrdersServiceImpl.java'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

old_str = 'if ("待发货".equals(dbOrder.getState())) {'
new_str = 'if ("待发货".equals(dbOrder.getState()) || "待收货".equals(dbOrder.getState()) || "换货待收货".equals(dbOrder.getState())) {'
code = code.replace(old_str, new_str)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(code)

print("Java Fixed!")
