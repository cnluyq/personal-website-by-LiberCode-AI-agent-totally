#!/bin/bash
# 个人网站 Flask 应用启动脚本
# 支持本地开发和 Docker 容器环境

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 默认配置
PORT=${PORT:-5000}
HOST=${HOST:-0.0.0.0}
FLASK_ENV=${FLASK_ENV:-production}

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  个人网站 Flask 应用启动脚本${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 获取脚本所在目录的父目录（项目根目录）
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

# 检查 Python 环境
echo -e "${BLUE}[1/4] 检查 Python 环境...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}错误: 未找到 Python3${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo -e "${GREEN}✓ 找到 $PYTHON_VERSION${NC}"

# 检查虚拟环境或安装依赖
echo -e "${BLUE}[2/4] 检查依赖...${NC}"
if [ -f "requirements.txt" ]; then
    if ! python3 -c "import flask" 2>/dev/null; then
        echo -e "${YELLOW}未检测到 Flask，正在安装依赖...${NC}"
        pip3 install -r requirements.txt --user
    else
        echo -e "${GREEN}✓ 依赖已安装${NC}"
    fi
else
    echo -e "${YELLOW}警告: 未找到 requirements.txt${NC}"
fi

# 检查数据文件
echo -e "${BLUE}[3/4] 检查数据文件...${NC}"
if [ ! -d "data" ]; then
    echo -e "${RED}错误: 未找到 data 目录${NC}"
    exit 1
fi

for file in profile.json skills.json projects.json; do
    if [ ! -f "data/$file" ]; then
        echo -e "${YELLOW}警告: 未找到 data/$file${NC}"
    fi
done
echo -e "${GREEN}✓ 数据文件检查完成${NC}"

# 检查模板和静态文件
echo -e "${BLUE}[4/4] 检查模板和静态资源...${NC}"
if [ ! -d "templates" ]; then
    echo -e "${RED}错误: 未找到 templates 目录${NC}"
    exit 1
fi

if [ ! -d "static" ]; then
    echo -e "${YELLOW}警告: 未找到 static 目录${NC}"
fi
echo -e "${GREEN}✓ 资源检查完成${NC}"

echo ""
echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}  ✓ 所有检查通过${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""
echo -e "启动参数:"
echo -e "  - 主机: ${YELLOW}$HOST${NC}"
echo -e "  - 端口: ${YELLOW}$PORT${NC}"
echo -e "  - 环境: ${YELLOW}$FLASK_ENV${NC}"
echo ""
echo -e "${GREEN}正在启动 Flask 应用...${NC}"
echo ""

# 设置环境变量并启动
export FLASK_APP=app.py
export FLASK_ENV=$FLASK_ENV
export PORT=$PORT
export HOST=$HOST

python3 app.py
