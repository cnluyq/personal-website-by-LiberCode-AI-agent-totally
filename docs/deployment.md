# 个人网站部署文档

本文档介绍如何部署个人 Flask 网站应用。

---

## 快速开始

### 方式一：Docker 部署（推荐）

#### 1. 构建镜像
```bash
docker build -t personal-website:latest .
```

#### 2. 运行容器
```bash
# 标准启动
docker run -d -p 5000:5000 --name personal-website personal-website:latest

# 带环境变量启动
docker run -d -p 5000:5000 \
  -e SECRET_KEY=your-production-secret \
  -e FLASK_DEBUG=false \
  --name personal-website \
  personal-website:latest
```

#### 3. 访问应用
打开浏览器访问：**http://localhost:5000**

---

### 方式二：直接部署

#### 1. 安装依赖
```bash
# 创建虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

#### 2. 启动脚本
**Linux/Mac:**
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

**Windows:**
```bash
python app.py
```

#### 3. 访问应用
打开浏览器访问：**http://localhost:5000**

---

## 环境变量配置

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| `PORT` | 5000 | 应用服务端口 |
| `SECRET_KEY` | dev-secret-key | Flask 密钥（生产环境必须修改） |
| `FLASK_DEBUG` | true | 调试模式（生产环境设为 false） |
| `FLASK_ENV` | development | 运行环境（production/development） |

---

## Docker Compose 部署

创建 `docker-compose.yml`：

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - SECRET_KEY=your-production-secret-key
      - FLASK_ENV=production
      - FLASK_DEBUG=false
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/')"]
      interval: 30s
      timeout: 3s
      retries: 3
```

启动命令：
```bash
docker-compose up -d
```

---

## 生产环境优化建议

### 1. 使用 Gunicorn 作为 WSGI 服务器
修改 Dockerfile 最后一行：
```dockerfile
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### 2. 使用反向代理（Nginx）
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 3. HTTPS 配置
- 使用 Let's Encrypt 免费证书
- 配置 SSL/TLS 加密

---

## 常用命令

### 容器管理
```bash
# 查看日志
docker logs -f personal-website

# 重启容器
docker restart personal-website

# 停止并删除容器
docker stop personal-website && docker rm personal-website
```

### 镜像管理
```bash
# 查看镜像
docker images

# 删除旧镜像
docker rmi personal-website:latest
```

---

## 故障排查

### 端口冲突
如果 5000 端口被占用：
```bash
# Linux/Mac: 查找并结束占用端口的进程
lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill -9

# 或使用其他端口启动
docker run -d -p 8080:5000 --name personal-website personal-website:latest
```

### 检查应用状态
```bash
# 测试健康检查
curl http://localhost:5000/

# 查看容器状态
docker ps
```

---

## 项目结构

```
personal-website/
├── app.py                 # Flask 主应用
├── requirements.txt       # Python 依赖
├── Dockerfile            # Docker 镜像配置
├── docker-compose.yml    # Docker Compose 配置（可选）
├── .dockerignore         # Docker 忽略文件
├── scripts/
│   └── start.sh         # 启动脚本
├── docs/
│   └── deployment.md    # 本文件
├── data/                # JSON 数据文件
├── templates/           # HTML 模板
└── static/              # CSS/JS/图片资源
```

---

## 技术支持

- Flask 文档: https://flask.palletsprojects.com/
- Docker 文档: https://docs.docker.com/

---

**最后更新**: 2024年
