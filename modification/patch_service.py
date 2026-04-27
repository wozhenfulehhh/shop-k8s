import sys

filepath = 'd:/mall/shop/springboot/src/main/java/com/example/springboot/service/impl/OrdersServiceImpl.java'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

import re
pattern_refund = re.compile(r'@Override\s+public void refund\(Orders orders\).*?(?=@Override\s+public void exchange\(Orders orders\))', re.S)

new_refund = '''@Override
    public void refund(Orders orders) {
        Orders dbOrder = ordersMapper.selectById(orders.getId());
        if (dbOrder == null) {
            throw new ServiceException("201", "订单不存在");
        }

        // 毕设亮点：基于真实场景的时间状态流转
        // 1. 未发货直接退款 ("待发货" 状态下用户点击)
        if ("待发货".equals(dbOrder.getState())) {
            dbOrder.setState("已退款");
            ordersMapper.updateById(dbOrder);
            // 退还用户的余额
            User user = userMapper.selectById(dbOrder.getUserId());
            user.setAccount(user.getAccount() + dbOrder.getPrice());
            userMapper.updateById(user);
            // 恢复商品库存和销量
            Goods goods = goodsMapper.selectById(dbOrder.getGoodsId());
            goods.setStore(goods.getStore() + dbOrder.getNums());
            goods.setSales(goods.getSales() - dbOrder.getNums());
            goodsMapper.updateById(goods);
        }
        // 2. 已收货（已完成、换货已完成）状态下，前端根据不同时间段发送了对应的退款请求
        else if ("已完成".equals(dbOrder.getState()) || "换货已完成".equals(dbOrder.getState())) {
            if (dbOrder.getReceiveTime() != null) {
                cn.hutool.core.date.DateTime recTime = cn.hutool.core.date.DateUtil.parse(dbOrder.getReceiveTime());
                long days = cn.hutool.core.date.DateUtil.betweenDay(recTime, cn.hutool.core.date.DateUtil.date(), true);
                
                if (days <= 7) {
                    // 收货后7天内，免审核，直接退款
                    dbOrder.setState("已退款");
                    ordersMapper.updateById(dbOrder);
                    // 退款扣减逻辑
                    User user = userMapper.selectById(dbOrder.getUserId());
                    user.setAccount(user.getAccount() + dbOrder.getPrice());
                    userMapper.updateById(user);
                    // 恢复库存
                    Goods goods = goodsMapper.selectById(dbOrder.getGoodsId());
                    goods.setStore(goods.getStore() + dbOrder.getNums());
                    goods.setSales(goods.getSales() - dbOrder.getNums());
                    goodsMapper.updateById(goods);
                } else if (days <= 15) {
                    // 7天以上，15天以内，需要审核（状态变为：申请退款中）
                    dbOrder.setState("申请退款中");
                    ordersMapper.updateById(dbOrder);
                } else {
                    throw new ServiceException("201", "订单收货已超过15天，无法申请退款");
                }
            } else {
                 dbOrder.setState("申请退款中");
                 ordersMapper.updateById(dbOrder);
            }
        } 
        // 3. 已发货或待收货状态下申请退款
        else if ("待收货".equals(dbOrder.getState()) || "换货待收货".equals(dbOrder.getState())) {
            dbOrder.setState("申请退款中");
            ordersMapper.updateById(dbOrder);
        }
        // 4. 管理员审批退款 ("申请退款中" 状态下管理员点击)
        else if ("申请退款中".equals(dbOrder.getState())) {
            dbOrder.setState("已退款");
            ordersMapper.updateById(dbOrder);
            // 退还用户的余额
            User user = userMapper.selectById(dbOrder.getUserId());
            user.setAccount(user.getAccount() + dbOrder.getPrice());
            userMapper.updateById(user);
            // 恢复商品库存和销量
            Goods goods = goodsMapper.selectById(dbOrder.getGoodsId());
            goods.setStore(goods.getStore() + dbOrder.getNums());
            goods.setSales(goods.getSales() - dbOrder.getNums());
            goodsMapper.updateById(goods);
        } else {
            throw new ServiceException("201", "当前状态不支持退款/取消订单，当前状态为: " + dbOrder.getState());
        }
    }

'''

pattern_exchange = re.compile(r'@Override\s+public void exchange\(Orders orders\).*?(?=\n}\n*$|\n}$)', re.S)

new_exchange = '''@Override
    public void exchange(Orders orders) {
        Orders dbOrder = ordersMapper.selectById(orders.getId());
        if (dbOrder == null) {
            throw new ServiceException("201", "订单不存在");
        }

        // 若处于已收货状态（已完成），校验是否超过15天无理由换货期
        if ("已完成".equals(dbOrder.getState())) {
            if (dbOrder.getReceiveTime() != null) {
                cn.hutool.core.date.DateTime recTime = cn.hutool.core.date.DateUtil.parse(dbOrder.getReceiveTime());
                if (cn.hutool.core.date.DateUtil.betweenDay(recTime, cn.hutool.core.date.DateUtil.date(), true) > 15) {
                    throw new ServiceException("201", "订单收货已超过15天，无法申请换货");
                }
            }
            // 毕设亮点：换货一律需要审核
            dbOrder.setState("申请换货中");
            ordersMapper.updateById(dbOrder);
        } else if ("申请换货中".equals(dbOrder.getState())) {
            // 这部分逻辑配合后台管理人员操作，同意换货并重发货物，需重置发货时间
            dbOrder.setState("换货待收货");
            dbOrder.setSendTime(cn.hutool.core.date.DateUtil.now());
            ordersMapper.updateById(dbOrder);
        } else {
            throw new ServiceException("201", "当前状态不支持换货处理，当前状态为: " + dbOrder.getState());
        }
    }'''

content = pattern_refund.sub(new_refund, content)
content = pattern_exchange.sub(new_exchange, content)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated ServiceImpl")
