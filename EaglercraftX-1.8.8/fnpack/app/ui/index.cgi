#!/bin/bash

# 静态文件路径
BASE_PATH="/var/apps/EaglercraftX-1.8.8/target/www"

# 版本选择
MCver="${wizard_type:-1}"
if [ "$MCver" = "1" ]; then
    REL_PATH="EaglercraftX_1.8_u53_Offline.html"
else
    REL_PATH="EaglercraftX_1.8_WASM-GC_Offline.html"
fi

# 简单防御（防止路径穿越）
TARGET_FILE="${BASE_PATH}/${REL_PATH}"
if echo "$TARGET_FILE" | grep -q '\.\.'; then
    echo "Status: 400 Bad Request"
    echo "Content-Type: text/plain; charset=utf-8"
    echo ""
    echo "Bad Request"
    exit 0
fi

# 判断文件是否存在
if [ ! -f "$TARGET_FILE" ]; then
    echo "Status: 404 Not Found"
    echo "Content-Type: text/plain; charset=utf-8"
    echo ""
    echo "404 Not Found: ${REL_PATH}"
    exit 0
fi

# 根据文件后缀自动判断 MIME 类型
case "$REL_PATH" in
    *.html) CONTENT_TYPE="text/html" ;;
    *.js)   CONTENT_TYPE="application/javascript" ;;
    *.wasm) CONTENT_TYPE="application/wasm" ;;
    *.css)  CONTENT_TYPE="text/css" ;;
    *.json) CONTENT_TYPE="application/json" ;;
    *)      CONTENT_TYPE="application/octet-stream" ;;
esac

# 输出 HTTP 响应头
echo "Content-Type: ${CONTENT_TYPE}; charset=utf-8"
echo "Cache-Control: public, max-age=31536000"
echo ""

# 输出文件内容
cat "$TARGET_FILE"