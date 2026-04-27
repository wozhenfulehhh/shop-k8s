import sys

file_path = r'd:\mall\shop\springboot\src\main\java\com\example\springboot\service\impl\OrdersServiceImpl.java'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

idx = code.find('if ("待发货".equals(dbOrder.getState())) {')
if idx != -1:
    print("Found at", idx)
    print(repr(code[idx-100:idx+100]))
