# Crawler

独立的信息采集与内容处理项目，从 [stock-lab](https://github.com/artinte/stock-lab) 拆分而来。负责通用网页采集、资讯聚合、内容处理、自动化发布、通知和 YouTube 频道监控；股票行情、财务模型、估值与量化策略仍由 stock-lab 负责。

## 模块结构

- `common/`：通用辅助能力
- `config/`：RSS 与频道配置
- `core/`：采集基类、浏览器和数据模型
- `manager/`：模型与任务管理
- `phone/`：移动端控制和 OCR
- `pipelines/`：清洗、去重、摘要、发布与通知
- `schedule/`：定时任务与监控
- `sources/`：官方与趋势信息源
- `spiders/`：网站、RSS、平台与 YouTube 采集器
- `integrations/youtube/`：YouTube 信息流服务、FastAPI 路由和管理页面

## YouTube 信息流

频道配置位于 `config/youtube_channel.json`。API Key 通过环境变量 `YOUTUBE_API_KEY` 配置，不要提交密钥或真实的 `.env` 文件。

在仓库根目录安装 YouTube 服务依赖：

```bash
pip install -r requirements-youtube.txt
```

从仓库所在目录的上一级启动（仓库目录名为 `crawler`）：

```bash
YOUTUBE_API_KEY=your_api_key uvicorn crawler.integrations.youtube.app:app --reload
```

管理页面：`http://127.0.0.1:8000/youtube`；API 文档：`http://127.0.0.1:8000/docs`。运行数据默认保存在 `data/youtube/`，不要提交到版本库。

## 采集处理流程

```text
sources -> spiders -> normalize/deduplicate -> pipelines -> storage/notification/publisher
```

## 开发约定

- 采集逻辑与业务展示分离；API Key 不返回前端。
- 运行数据、缓存、日志和密钥不进入版本库。
- 新增采集器时同步补充测试与依赖说明。
- 不在本仓库维护股票领域模型、估值或量化策略。

## 来源

通用采集模块迁移自 [stock-lab/crawler](https://github.com/artinte/stock-lab/tree/develop/crawler)；YouTube 信息流的服务、配置、管理页面与测试也统一放在本仓库。
