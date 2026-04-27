import re

file_path = r'd:\mall\shop\vue\src\views\front\Orders.vue'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

# Just print the cancelOrder body
start_idx = code.find('cancelOrder(row)')
if start_idx != -1:
    print(code[start_idx:start_idx+500])
