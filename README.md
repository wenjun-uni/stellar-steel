# 星环钢铁

![Stellar Steel](showcase/cover.svg)

[English](README.en.md) · [架构、开发与路线图](DEVELOPMENT.md) · [自动测试](https://github.com/wenjun-uni/stellar-steel/actions/workflows/checks.yml) · **[在线演示](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/stellar-steel/)** · [发布版本](https://github.com/wenjun-uni/stellar-steel/releases)

用三维场景浏览炼铁、炼钢的设备布局与工艺节点。

![Stellar Steel · 示例画面](showcase/preview.png)

## 体验路线

打开全流程设备列表，选中设备定位，在节点详情中查看说明。拖动场景旋转视角，滚轮缩放。页面内的操作指南可随时重新打开。

入口、样式、几何建模和交互逻辑都在 `index.html`。如要修改设备布局，可先搜索界面里的设备名，再定位对应的构建函数。

## 运行

在仓库根目录执行以下命令。需要 Python 3 和支持 WebGL 的现代浏览器，无需安装 npm 依赖。

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

访问 [本地演示](http://127.0.0.1:8080/)，在终端按 Ctrl+C 停止服务。首次加载会从 jsDelivr 获取 Three.js 和对应版本的扩展。若画面空白，请检查 CDN 访问、浏览器硬件加速与显卡支持。

## 使用边界

场景由代码生成。设备读数、工艺参数与运行状态用于交互演示，没有连接工厂控制器，不能用于生产调度或设备操作。

## 相关项目

[Nexus Energy](https://github.com/wenjun-uni/nexus-energy) · [Battery Line Twin](https://github.com/wenjun-uni/battery-line-twin) · [作品目录](https://github.com/wenjun-uni/wenjun-uni)

## 许可范围

本项目的原创代码采用 [MIT 许可](LICENSE)。上游代码、第三方数据、素材和商标分别遵循原有条款。
