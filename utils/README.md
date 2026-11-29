# 通用代码

`code/API` 与 `code/legacy_utils` 保存共享大模型 API、文本预处理和评估结果组合工具。

`code/workspace_paths.py` 提供目录定位及历史路径转换；`code/path_catalog.json` 保存转换关系。

论文实验对应关系见 [PAPER_RESULTS.md](../PAPER_RESULTS.md)，运行方式见
[REPRODUCING.md](../REPRODUCING.md)。`code/verify_release.py` 只核对语法、文件和路径；
`code/release_archive.py` 打包或核对下载 ZIP，不调用模型或求解器。

`code/plot_fonts.py` 在系统字体中寻找论文绘图字体；也可通过 `PAPER_FONT_DIR` 指定字体目录。
复现所需的原版本随完整实验 ZIP 放在 `attribution/results/reproduction_sources`，无需本地历史备份。
