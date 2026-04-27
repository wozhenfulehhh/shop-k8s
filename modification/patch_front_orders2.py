import re

filepath = 'd:/mall/shop/vue/src/views/front/Orders.vue'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('!this.isInSevenDays(row.receiveTime)', '!this.isInFifteenDays(row.receiveTime)')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated frontend orders again")
