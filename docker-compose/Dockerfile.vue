FROM nginx:alpine

# 复制 Nginx 路由配置（解决 Vue History 模式刷新 404 及代理后端）
COPY vue/default.conf /etc/nginx/conf.d/default.conf

# 将本地刚刚打包好的 dist 静态页面文件夹复制到 Nginx 的发布目录中
COPY vue/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
