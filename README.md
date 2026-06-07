# 国学宝典 · AI 国学门户

> 观天之道，执天之行。

深色古典风 AI 国学门户网站，集八字推演、姓名打分、每日黄历、国学文章于一体。

**无需注册 · 无数据留存 · 完全免费 · 隐私安全**

## 预览

- 故宫深色古典风 UI
- 八字四柱推演 + AI 命理解读
- 每日运势 / 宜忌
- 国学文章精选

## 快速开始

```bash
# 安装依赖
pip install lunardate

# 确保 Ollama 已安装
ollama pull qwen3:8b

# 启动
cd guoxue-treasure
python3 server.py
```

浏览器打开 http://localhost:8868

## 技术栈

| 层 | 技术 |
|---|------|
| 前端 | 纯 HTML/CSS/JS，古典深色风 |
| 后端 | Python http.server，零依赖 |
| AI | Ollama + qwen3:8b |
| 八字 | 纯 Python 实现 |

## 页面

| 页面 | 路径 | 状态 |
|------|------|------|
| 首页 | `/` | ✅ |
| 八字推演 | `/bazi` | ✅ |
| 姓名打分 | `/naming` | 🚧 开发中 |
| 每日黄历 | `/almanac` | 🚧 开发中 |
| 国学文章 | `/articles` | ✅ |

## License

MIT
