import os

filepath = r'd:\mall\shop\docker-compose.yml'

content = """version: '3.8'

services:
  # 1. 数据库服务：通过您自己的 Dockerfile.mysql 构建镜像
  mysql-service:
    build:
      context: .
      dockerfile: Dockerfile.mysql
    image: shop-mysql:v1
    container_name: shop-mysql
    restart: always
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql

  # 2. 后端服务：通过原有的 openjdk Dockerfile 构建镜像
  backend-service:
    build:
      context: .
      dockerfile: Dockerfile
    image: shop-backend:v1
    container_name: shop-backend
    restart: always
    ports:
      - "9999:9999"
    environment:
      - TZ=Asia/Shanghai
      # 修改此处，通过服务名 mysql-service 直接调用
      - SPRING_DATASOURCE_URL=jdbc:mysql://mysql-service:3306/bli_mall?useSSL=false&useUnicode=true&characterEncoding=UTF-8&serverTimezone=Asia/Shanghai&allowPublicKeyRetrieval=true
      - SPRING_DATASOURCE_USERNAME=root
      - SPRING_DATASOURCE_PASSWORD=root
    depends_on:
      - mysql-service

  # 3. 前端服务：通过新加的 Dockerfile.vue 构建镜像
  frontend-service:
    build:
      context: .
      dockerfile: Dockerfile.vue
    image: shop-frontend:v1
    container_name: shop-frontend
    restart: always
    ports:
      - "80:80"
    depends_on:
      - backend-service

volumes:
  mysql_data:
"""

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("docker-compose updated!")
