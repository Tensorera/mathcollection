# mathcollection

GTM 英文排版与校订协作库。303 个编号、304 份英文初排稿，GTM095 分为 GTM095-1、GTM095-2。初排稿仍可能存在 OCR 和排版错误。本地 Astra 校订独立进行，结果由维护者按册合并。

| 路径 | 内容 |
| --- | --- |
| [ConvertedLatex(EN)](ConvertedLatex%28EN%29/) | 每册的 main.tex、纯书名页、章节、正文引用的插图和原页定位信息 |
| [ConvertedLatex(CN)](ConvertedLatex%28CN%29/) | 按册预留的中文译稿目录，尚未开工 |
| [Exercise](Exercise/) | 按册预留的习题归档目录，尚未开工 |

## 编译一册

安装 Bash、XeLaTeX 和 Latin Modern Roman / Math 字体。推荐完整 TeX Live，确保 fontconfig 能找到上述字体。仓库根目录执行以下命令。

```bash
bash build.sh GTM001
```

脚本关闭 shell escape，运行两遍。打开 `ConvertedLatex(EN)/GTM001/build/main.pdf`，检查第二遍日志和实际渲染页面。书名取自原件目录并做了清理，仍待核实。原件、扫描开篇、编译产物和工作日志留在本地。页码以本次编译为准。

## 参与校订

先读 [AGENTS.md](AGENTS.md)。在 Issues 认领维护者开放的范围，用独立分支提交 PR。本仓库公开可读。请勿在 Issue、PR 或分支中上传原件、私人资料或凭据。原著权利归相应权利人所有。
