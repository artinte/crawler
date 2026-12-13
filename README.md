# Crawler

独立的信息采集与内容处理项目。该仓库从 [stock-lab](https://github.com/artinte/stock-lab) 的 `crawler/` 模块迁出，后续专注于通用网页采集、资讯聚合、内容处理、自动化发布与通知。

## 处理流程

```text
sources -> crawler -> filter/process -> summary -> generator -> publisher/notification
```

## 目录结构

- `common/`：通用辅助能力
- `config/`：采集配置与 RSS 源配置
- `core/`：爬虫基类、浏览器与数据模型
- `manager/`：模型与任务管理
- `phone/`：移动端控制与 OCR
- `pipelines/`：内容清洗、去重、摘要、发布与通知流程
- `schedule/`：定时任务与监控
- `sources/`：官方与趋势信息源
- `spiders/`：具体网站、RSS 与平台采集器

## 开发说明

本次迁移保留原有采集模块，并补回独立运行入口与 RSS 测试。安装项目依赖：

```bash
pip install -r requirements.txt
```

运行入口位于 `tools/crawler.py`。雪球自动评论会尝试使用可选的股票代码映射工具；未安装该工具时，采集、摘要等其他流程仍可独立使用。

## 来源

原始代码位于 [stock-lab/crawler](https://github.com/artinte/stock-lab/tree/develop/crawler)。
