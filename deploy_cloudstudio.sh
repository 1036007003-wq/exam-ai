#!/bin/bash
# 一建市政AI辅导 - CloudStudio部署脚本

echo "🚀 开始部署到CloudStudio..."

# 检查CloudStudio CLI
if ! command -v cloudstudio &> /dev/null; then
    echo "❌ CloudStudio CLI未安装"
    echo "请先安装：npm install -g @cloudstudio/cli"
    exit 1
fi

# 登录检查
if ! cloudstudio whoami &> /dev/null; then
    echo "🔐 请先登录CloudStudio"
    cloudstudio login
fi

# 创建workspace
echo "📦 创建CloudStudio workspace..."
cloudstudio workspaces create \
    --name "exam-ai" \
    --description "一建市政AI辅导系统" \
    --template "python-3.13" \
    --git-repo "https://github.com/1036007003-wq/exam-ai.git"

echo "✅ 部署完成！"
echo "🔗 访问：https://cloudstudio.net/workspace/exam-ai"

# 部署后自动安装依赖
echo "📦 安装依赖..."
cloudstudio exec exam-ai -- pip install -r requirements.txt

# 启动Web服务
echo "🚀 启动Web服务..."
cloudstudio exec exam-ai -- python web/app.py --port 8080

echo "✅ 部署成功！"
echo "🔗 在线访问：https://exam-ai.cloudstudio.net"
