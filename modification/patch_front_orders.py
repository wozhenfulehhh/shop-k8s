import re

filepath = 'd:/mall/shop/vue/src/views/front/Orders.vue'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add isInFifteenDays method and isAfterFifteenDaysFromReceive
replacement1 = '''
      isInFifteenDays(time) {
        if (!time) return false; // 毕设亮点：如果没有收货时间，默认不可售后
        const orderTime = new Date(time).getTime();
        const now = new Date().getTime();
        const days = (now - orderTime) / (1000 * 60 * 60 * 24);
        return days <= 15;
      },
      // 毕设亮点：严格的时间链控制，判断收货（已完成）后是否已经超出15天
      isAfterFifteenDaysFromReceive(receiveTime) {
        if (!receiveTime) return true;
        const recTime = new Date(receiveTime).getTime();
        const now = new Date().getTime();
        const days = (now - recTime) / (1000 * 60 * 60 * 24);
        return days > 15;
      },
      isInSevenDays(time) {'''
content = content.replace('      isInSevenDays(time) {', replacement1.strip())

# 2. Replace isInSevenDays with isInFifteenDays in template
content = content.replace('isInSevenDays(scope.row.receiveTime)', 'isInFifteenDays(scope.row.receiveTime)')

# 3. Replace isAfterSevenDaysFromReceive with isAfterFifteenDaysFromReceive in template
content = content.replace('isAfterSevenDaysFromReceive(scope.row.receiveTime)', 'isAfterFifteenDaysFromReceive(scope.row.receiveTime)')

# 4. Replace in refund method checks: 
# if(!this.isInFifteenDays(row.receiveTime)){ ... "超过15天无理由...
# The script can use regex for this
content = re.sub(r'if\(!this\.isInSevenDays\(row\.receiveTime\)\)\{([\s\S]*?)7天天([\s\S]*?)\}', r'if(!this.isInFifteenDays(row.receiveTime)){\115天\2}', content)

content = re.sub(r'7天无理由退款期', r'15天售后服务期', content)
content = content.replace('超过7天，无法申请换货', '超过15天，无法申请换货')
content = content.replace('超出7天（超出7天后允许删除记录）', '超出15天（超出15天后允许删除记录）')
content = content.replace('强制收货满7天后才展示删除功能', '强制收货满15天后才展示删除功能')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated frontend orders")
