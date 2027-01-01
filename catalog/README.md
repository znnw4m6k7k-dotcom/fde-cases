# FDE 案例检索台

[下载单文件检索台](https://raw.githubusercontent.com/znnw4m6k7k-dotcom/fde-cases/main/catalog/index.html)后用浏览器打开。若浏览器显示源码，请将文件另存为 index.html。另有[三个虚构业务 Demo](lab.html)，可从 GitHub 文件页下载后离线试算和导出清单。

可试搜「工厂 质检」「询价」「录音」或英文公司名。搜索为关键词包含匹配，空格表示同时匹配。中文标签由规则生成，行业按应用场景分类。结果仅供调研，不代表本团队交付或独立核验。引用前请打开原始来源，核对日期、样本和效果。技术参考仅列项目链接和自写导读，未包含第三方代码。

## 行业调研

[华美乐家居｜历史案例库与智能体内部评审稿（溯源版）](research/homello-home-improvement.md)整理公开行业资料、开源项目和社区方案，以及基于公开资料提出的选题。项目阶段与功能状态以文内标注为准。

## 数据与重建

3,023 条外部记录来自 Abbas Al Mahdi 的 [AI Use Cases Library](https://github.com/abbasmahdi-ai/ai-use-cases-library/tree/6e5ad2f807b100cbcd06ec04fdca3a476999612e)，原数据及改编数据按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。保留案例编号、组织、标题、领域和首个来源链接，补充中文分类与检索词。索引未复制原始客户资料。来源页面可能变更。

从本目录运行以下命令（Python 3.9+）。

```sh
curl -fsSL https://raw.githubusercontent.com/abbasmahdi-ai/ai-use-cases-library/6e5ad2f807b100cbcd06ec04fdca3a476999612e/data/use-cases.csv -o upstream.csv
python3 build.py upstream.csv
```

技术参考从 resources.tsv 按行读取，竖线分隔。请只在末尾追加以保持已有编号。更新上游前核对许可、字段、行业映射、记录数、校验值和来源链接。公开构建只读取指定数据，禁止提交内部合并页。
