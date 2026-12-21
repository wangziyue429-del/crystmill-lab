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
- 尚未训练快速预测模型、未实现 MPC，也未进行真实实验验证。页面标为待开展。
- 2019 参考论文 DOI 10.1016/j.compchemeng.2019.04.025。模型假设与差异集中在机理页。
- index.html / style.css / app.js 为可编辑的网站源代码。未改动原 PBM 源码。
