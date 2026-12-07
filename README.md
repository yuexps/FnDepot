# FnDepot

飞牛 fnOS 第三方应用仓库（源名称：`MSFXP`），索引文件为 [`fnpack.json`](./fnpack.json)。

## 应用目录

| 应用 | 分类 | 架构 | 类型 | 简介 |
| :--- | :---: | :---: | :---: | :--- |
| [DeepSeek Harness](./deepseek.harness/README.md) | AI赋能 | `x86` / `arm` | Native | DeepSeek Harness 一键部署与可视化管理 |
| [QwenPaw](./qwenpaw_yuexps/README.md) | AI赋能 | `all` | Native | 本地与云端均可部署的 AI 个人助理 |
| [Antigravity](./antigravity/README.md) | AI赋能 | `x86` | Native | 本地 AI 多账号与协议中转管理 |
| [PodNote](./m.text.editor/README.md) | 编程开发 | `x86` / `arm` | Native | 基于 Monaco Editor 的轻量文本编辑器与 Web 终端 |
| Chrome for Testing | 编程开发 | `x86` | Native | 适配 Playwright 自动化的 Chrome 浏览器运行环境 |
| [Docker Updater](./docker.updater/README.md) | 系统工具 | `x86` / `arm` | Native | Docker 容器更新检测、升级与通知管理 |
| Lucky | 系统工具 | `x86` / `arm` | Native | 动态域名、反向代理、端口转发、STUN 与证书管理 |
| Firefox | 系统工具 | `all` | Docker | 支持 Web 远程访问的桌面 Firefox 浏览器 |
| [iVentoy](./iventoy/README.md) | 系统工具 | `x86` | Native | 基于 PXE 协议的多机网络启动与装机工具 |
| [V2](./v2raya/README.md) | 系统工具 | `x86` / `arm` | Native | Network management tool with web UI |
| [2FMusic](./yuexps.2fmusic/README.md) | 影音娱乐 | `all` | Native | 轻量本地音乐播放器，支持元数据、歌词与网易云集成 |
| [MoviePilot](./moviepilot/README.md) | 影音娱乐 | `x86` | Docker | 智能化个人媒体库管理工具 |
| [OmniBox](./omnibox/README.md) | 影音娱乐 | `x86` | Docker | 一站式影视聚合与直播源管理 |
| [LunaTV](./lunatv/README.md) | 影音娱乐 | `all` | Docker | 跨平台影视聚合播放服务 |
| [LunaTV Enhanced](./lunatv-enhanced/README.md) | 影音娱乐 | `all` | Docker | 基于 MoonTV 增强的全功能影视聚合平台 |
| [网易云API](./netease/README.md) | 影音娱乐 | `x86` | Docker | 网易云音乐 API 服务接口 |
| [Reader](./reader/README.md) | 生活服务 | `all` | Native | 开源网络小说阅读器，支持书源、多用户与 WebDAV |
| [轻阅读](./read/README.md) | 生活服务 | `x86` | Docker | 轻阅读全端同步后端服务 |
| [MCSManager](./mcsmanager/README.md) | 游戏地带 | `all` | Native | Minecraft 与 Steam 游戏服务器管理面板 |
| EaglercraftX-1.8.8 | 游戏地带 | `all` | Native | 浏览器版 Minecraft 1.8.8 |
| [USB Fan](./yuexps-usb-fan/README.md) | 硬件驱动 | `x86` / `arm` | Native | USB 继电器温控程序 |

## 目录结构

- `<app>/`：应用图标、预览图、说明文档及打包配置
- `.github/workflows/`：自动构建、签名打包与索引同步工作流
- `tools/`：共享的 `fnpack` 打包工具
- `fnpack.json`：FnDepot V2 应用源索引
