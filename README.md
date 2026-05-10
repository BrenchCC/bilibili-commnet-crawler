# Bilibili 评论爬虫
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10+-brightgreen.svg)](https://www.python.org/downloads/release/python-3100/)

一个基于 `bilibili-api` 批量爬取B站视频评论的 Python 脚本

## 📁 项目结构

```
.
├── main.py              # 主程序
├── util.py              # 工具函数模块
├── cookie.txt           # 浏览器cookie
├── video_list.csv       # 视频列表（需自行创建）
└── result_comment/      # 评论数据输出目录
    └── <标题>.csv
```

## ✨ 功能特点

- 🚀 批量爬取多个视频的评论
- 📊 自动保存为 CSV 格式
- 🎯 支持分页爬取

## 📦 安装依赖

```bash
pip install pandas tqdm requests
```

## 🚀 使用方法

1. 准备请求头：
   - 登录[B站](https://www.bilibili.com)，打开开发者工具
   - 刷新页面，在 `网络` 标签中找到任意请求
   - 复制 `标头` 中的 `Cookie` 到 `cookie.txt` ，同时检查 `User-Agent` 和 `Referer` 
   
2. 准备视频列表 `video_list.csv`：
   | video_title | video_bv |
   |-------------|----------|
   | <标题>     | <bv号>   |

3. 运行脚本

   ```bash
   python main.py
   ```

4. 查看结果

   评论数据 `<标题>.csv` 将保存在 `./result_comment/` 目录下




## ⚙️ 配置说明

- `MAX_PAGES_PER_VIDEO = 30`：每个视频最多爬取的页数
