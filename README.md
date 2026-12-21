# CrystMill Lab

外置湿磨—间歇结晶耦合的科研控制台。网站本身不是 PBM 求解器，使用原项目已计算的结果；不包含私人资料、原始论文附件、导师记录或完整机理模型源码。

## 本地运行

直接打开 index.html，或在本目录运行：

    python -m http.server 8000

浏览 http://localhost:8000 。无需 Node / npm 或第三方 CDN。

## GitHub Pages

新建独立公开仓库 crystmill-lab，仅上传本目录的文件，保留已有私有仓库。Settings → Pages → Build and deployment → Deploy from a branch → main / (root) → Save。等待 GitHub 构建成功，使用 Pages 给出的地址。

## 数据与功能

- data.js: 从项目已完成的 CSV 按字段提取。build_data.py 用于从原项目重新导出（源数据不 bundled）。四组消融、六种启停策略及 580 条历史点。消融和启停比较为粗网格 20×6 μm，10 h 降温 + 2 h 保温。细网格 10×3 μm 原始对标与上述操作轨迹不同。
- 体积加权 D90 为等效粒径统计，不能当作平均长度。所有展示均为模拟，不是实验。
- 任务、验证状态、当前阶段、论文及文献记录保存在浏览器 localStorage。导出/导入 JSON 可备份及迁移；不会上传服务器，不能跨设备自动同步。
- 快速预测阶段已有纯仿真训练与独立批次验证；尚未实现闭环 MPC，也未进行真实实验验证。
- 2019 参考论文 DOI 10.1016/j.compchemeng.2019.04.025。模型假设与差异集中在机理页。
- index.html / style.css / app.js 为可编辑的网站源代码。未改动原 PBM 源码。

## 2026-12-21 研究更新

- 原网址及历史图保持不变。`app.js` 中 `TODAY` 为原独立分析包的公开聚合结果（无原始模型、训练轨迹、私人信息或完整数据文件）。来源：转速扫描 `speed_summary.csv`；阶段II `main_case_summary.csv`, `temperature_summary.csv`；阶段III `strategy_summary.csv`；阶段IV `summary_60min.csv`；机理交互补充 `challenge_metrics.csv`, `support_diagnostics.csv`, `branch_summary.csv`, `runtime_summary.csv`。
- 初筛0–60 RPS、N–F及温度轨迹、固定启停29个工况、预测主数据87批及补充8批已记录。不同网格和时间离散的比较明确区分；高转速告警、复杂模型压力失稳保留。
- 机械耗散能量为模拟代理，不代表电机实测电耗；快于数值PBM不代表工业闭环实时性。仅模拟、无实验验证；第五阶段闭环二值MPC待开展。
- 初次打开新版时补充公开项目任务与验证项，当前阶段前移至MPC，保留浏览器已有自定义任务、论文笔记与主题。任务仍仅本地保存。前四阶段为阶段性完成，并不表示物理参数与模型已经全部确认。
