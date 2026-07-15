# 信号豆 · Signal Bean

<p align="center">
  <strong>用红、黄、绿三色，让 Codex 的工作状态一眼可见。</strong>
</p>

<p align="center">
  <img src="assets/previews/idle.gif" width="128" alt="绿色空闲状态">
  <img src="assets/previews/running.gif" width="128" alt="红色执行中状态">
  <img src="assets/previews/waiting.gif" width="128" alt="黄色待处理状态">
</p>

信号豆是一只 Codex Desktop v2 动画宠物，以交通信号灯作为状态语言：绿色表示空闲，红色表示正在执行，黄色表示需要处理。

## 亮点

- 🚦 红、黄、绿状态语义明确，远看也能辨认。
- 🎞️ 标准 1536 × 2288 v2 图集，包含完整状态行与 16 向注视帧。
- 🧩 仅需 `pet.json` 和 `spritesheet.webp` 即可安装。
- 🔒 不读取会话、日志或账号数据，不需要后台服务。
- 🧪 附带结构校验结果、视觉 QA 记录和本地校验脚本。

## 状态设计

| Codex 状态 | 灯色 | 含义 | 预览 |
| --- | --- | --- | --- |
| `idle` | 🟢 绿色 | 空闲、可以打扰 | <img src="assets/previews/idle.gif" width="96" alt="Idle animation"> |
| `running` | 🔴 红色 | 正在执行任务 | <img src="assets/previews/running.gif" width="96" alt="Running animation"> |
| `waiting` | 🟡 黄色 | 等待输入或需要处理 | <img src="assets/previews/waiting.gif" width="96" alt="Waiting animation"> |
| `review` | 🟡 黄色 | 有内容需要审阅 | <img src="assets/previews/review.gif" width="96" alt="Review animation"> |
| `failed` | 🔴 红色 | 执行失败，需要关注 | <img src="assets/previews/failed.gif" width="96" alt="Failed animation"> |

```mermaid
stateDiagram-v2
    [*] --> 空闲_绿
    空闲_绿 --> 执行中_红: 开始任务
    执行中_红 --> 待处理_黄: 等待输入或审阅
    待处理_黄 --> 执行中_红: 继续执行
    执行中_红 --> 空闲_绿: 任务完成
    待处理_黄 --> 空闲_绿: 处理完成
```

## 图集总览

图集包含待机、左右奔跑、挥手、跳跃、失败、等待、执行、审阅和注视方向等完整帧组。

![Signal Bean v2 contact sheet](assets/contact-sheet.png)

![Signal Bean look directions](assets/look-directions.png)

## 安装

1. 下载本仓库，把整个目录复制到 `~/.codex/pets/signal-bean`。
2. 在 Codex 设置中选择“信号豆”。
3. 若希望灯色在整个任务期间持续显示，请开启“减少动态效果”。
4. 重启 Codex 一次。

也可以在 `~/.codex/config.toml` 已有的 `[desktop]` 段中合并以下两项，然后重启 Codex：

```toml
[desktop]
selected-avatar-id = "custom:signal-bean"
reduced-motion-preference = "on"
```

不要重复创建第二个 `[desktop]` 段。

## 为什么建议开启“减少动态效果”

在已验证的 Codex Desktop `26.707.9981` 中，普通动画模式会把非空闲状态播放三轮，然后回到 `idle` 行循环。因此红灯大约显示 2.5 秒后会再次变绿，即使任务还在运行。

开启“减少动态效果”后，播放器会保持当前状态的第一帧，直到原生任务状态改变：执行中持续红色、等待处理持续黄色、空闲持续绿色。

这一兼容方式的代价是宠物以静态状态帧显示，Codex 中受该偏好控制的其他动态效果也会减少。未来版本的 Codex Desktop 可能调整播放器行为。

## 本地验证

需要 Python 3 和 Pillow：

```powershell
python -m pip install -r .\requirements-dev.txt
python .\tools\validate_atlas.py .\spritesheet.webp
```

结构校验结果位于 [`qa/validation.json`](qa/validation.json)，人工视觉检查记录位于 [`qa/final-visual-qa.json`](qa/final-visual-qa.json)。

## 隐私边界

本仓库只包含宠物图集、公开预览、校验工具和文档。它不包含也不需要：

- Codex 会话、提示词或日志；
- 本机用户名、目录路径或配置备份；
- 账号、令牌、Cookie 或其他凭据；
- 修改 Codex 安装文件的补丁或注入代码。

## License

[MIT](LICENSE)。Codex is a trademark of OpenAI. This independent community project is not endorsed by OpenAI.
