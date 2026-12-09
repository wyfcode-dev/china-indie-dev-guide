# 国内免梯子 AI 建站与独立开发实战避坑清单（China Indie Dev Guide）

> 面向国内零基础学习者与独立开发者的实战索引：不讲空话，专注 **国内直连可用的免费 AI 建站工具、几十元一年的云主机避坑、1Panel 一键上线、Docker 自托管开源神器国内实测避坑** 与 **纯浏览器本地开发工具**。

<!-- AUTO-SYNC:BADGES:START -->
[![Live Portal](https://img.shields.io/badge/在线实战库-dsw.wyfcode.com-10b981?style=flat-square)](https://dsw.wyfcode.com/)
[![Collections](https://img.shields.io/badge/系统专题-3%20套完整路线-f59e0b?style=flat-square)](https://dsw.wyfcode.com/collections)
[![Guides](https://img.shields.io/badge/实战教程-13%20篇持续更新-6366f1?style=flat-square)](https://dsw.wyfcode.com/)
[![Local DevTools](https://img.shields.io/badge/纯本地工具-12%20款免登录-38bdf8?style=flat-square)](https://dsw.wyfcode.com/tools)
<!-- AUTO-SYNC:BADGES:END -->

<!-- AUTO-SYNC:UPDATED:START -->
> 🔄 本清单由 GitHub Actions 每日自动同步自 [`dsw.wyfcode.com/llms.txt`](https://dsw.wyfcode.com/llms.txt)
<!-- AUTO-SYNC:UPDATED:END -->

---

## 为什么维护这份清单？

在国内一个人从零做网站、跑通开源项目，最耗时间的从来不是写代码本身，而是反复撞在同样几堵墙上：

1. **教程默认国外环境**：动不动让你连国外模型、拉 GitHub / Docker Hub，国内一上手全线超时；
2. **术语和选购黑话多**：ECS、轻量应用服务器、反向代理、HTTPS、A 记录，新手买服务器极易踩次年天价续费坑；
3. **开源神器“能跑”和“国内好用”差很远**：官方 README 不会告诉你国内镜像、Telegram 告警不通替代方案、中文 OCR 语言包、Nginx 413 限制这些实战细节。

本仓库持续同步我们在 [**大神网 · 国内免梯子 AI 做网站与独立开发实战库**](https://dsw.wyfcode.com/) 亲测跑通的分步教程、专题手册与避坑清单，**所有链接长期维护，欢迎 Star 收藏备用**。

---

## 🗺️ 系统专题与工具入口（自动同步）

<!-- AUTO-SYNC:COLLECTIONS:START -->
| 专题合集 | 内容说明 |
| :--- | :--- |
| [**零基础用AI搓出能上线的网站（国内免费工具版）**](https://dsw.wyfcode.com/collections/3) | 全用国内直接能开的免费AI工具和模型，从零做出第一个网页，改掉丑界面、做换肤和手机适配，最后加上登录和数据库。 |
| [**个人网站上线与便宜云主机省钱避坑指南**](https://dsw.wyfcode.com/collections/4) | 先教0元白嫖上公网，再讲几十元一年的云主机选购与防续费坑，最后用 1Panel 点鼠标搞定域名和 HTTPS。 |
| [**开源项目与AI Skill国内无痛下载使用库**](https://dsw.wyfcode.com/collections/5) | 解决国内 GitHub 打不开、Docker 报错与 AI Skill 配置问题，持续整理亲测顺手的开源工具清单。 |
| [**12 款纯浏览器本地开发工具箱（免登录）**](https://dsw.wyfcode.com/tools) | JSON 格式化、时间戳、正则、二维码等，所有运算在浏览器本地完成，0 数据上传 |
<!-- AUTO-SYNC:COLLECTIONS:END -->

---

## 📚 最新实战教程与开源项目国内避坑清单（按最新自动同步）

<!-- AUTO-SYNC:GUIDES:START -->
- 等待首次 GitHub Actions 自动同步...
<!-- AUTO-SYNC:GUIDES:END -->

---

## ⚡ 国内开发高频加速与排错速查（可直接复制）

### 1. npm / pnpm 切换国内镜像源
```bash
npm config set registry https://registry.npmmirror.com
pnpm config set registry https://registry.npmmirror.com
```

### 2. Python pip 切换清华源
```bash
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### 3. Nginx / 1Panel 反代上传大文件报 `413 Request Entity Too Large`
```nginx
client_max_body_size 100M;
```

### 4. 纯本地免登录在线开发工具（浏览器本地运算，0 数据上传）
日常调试不想把敏感 JSON、JWT Token、正则样本贴到陌生第三方工具站，可直接使用：  
👉 [纯本地极速开发工具箱（12 款工具免登录可用）](https://dsw.wyfcode.com/tools)

包含：JSON 格式化与校验、Unix 时间戳互转、正则表达式测试、二维码本地生成与导出、JSON 转 TypeScript 接口、Base64 文本/图片互转、URL 编解码等。

---

## 参与补充 / 反馈想要实测的开源项目

如果你在折腾某个高星开源项目、AI Skill 或国内服务器部署时踩了坑，欢迎直接提 **Issue** 留言项目名，或者到 [实战库](https://dsw.wyfcode.com/) 看看最新更新的实测避坑卡片。

如果这份清单帮你在建站或部署时省下了哪怕半小时排错时间，欢迎点个 **Star ⭐** 支持持续更新！
