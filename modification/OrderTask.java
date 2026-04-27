package com.example.springboot.common;

import cn.hutool.core.date.DateUtil;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.example.springboot.entity.Orders;
import com.example.springboot.mapper.OrdersMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import java.util.Date;
import java.util.List;

/**
 * 订单相关的定时任务（例如：超过15天未点击确认收货自动变成已完成）
 * 供毕业设计使用，实现了真实电商场景里极其核心的流转规则。
 */
@Component
public class OrderTask {

    @Autowired
    private OrdersMapper ordersMapper;

    /**
     * 每天凌晨2点执行一次定时任务，检查所有“待收货”订单
     * 针对支付/发货超过15天还未确认收货的订单，系统自动将其状态修改为“已完成”。
     * (演示时为方便可以改成按小时甚至按分钟 @Scheduled(fixedRate = 60000))
     */
    @Scheduled(cron = "0 0 2 * * ?")
    public void autoReceiveOrders() {
        // 1. 查询所有处于“待收货”状态的订单
        LambdaQueryWrapper<Orders> queryWrapper = new LambdaQueryWrapper<>();
        queryWrapper.eq(Orders::getState, "待收货");
        List<Orders> ordersList = ordersMapper.selectList(queryWrapper);
        
        Date now = new Date();
        for (Orders order : ordersList) {
            // 2. 获取订单的生成/支付时间 (时间格式为 yyyy-MM-dd HH:mm:ss)
            Date orderTime = DateUtil.parse(order.getTime());
            if (orderTime != null) {
                // 3. 如果从下单当天算起已经超过了15天
                long days = DateUtil.betweenDay(orderTime, now, true);
                if (days >= 15) {
                    // 4. 将状态从“待收货”主动改为“已完成”
                    order.setState("已完成");
                    ordersMapper.updateById(order);
                }
            }
        }
        System.out.println("====== 定时任务：系统自动完成15天未收货的订单检查完毕 ======");
    }
}
