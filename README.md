# AXE Pro 1.5 · 视觉创意总监

中文优先的 Codex 设计 Skill。围绕一个具体需求比较创意、拆解参考、安排中文排版，并在交付前检查成品。

独立维护，基于 [AXE Visual Taste System](https://github.com/axe980828-tech/axe-visual-taste-system) 扩展。版本号属于本项目，与上游发布进度无关。

[下载 Skill](https://github.com/gao3jin-ui/axe-pro/releases/download/v1.5.0/axe-pro-1.5.0.zip) · [下载离线交互图鉴](https://github.com/gao3jin-ui/axe-pro/releases/download/v1.5.0/axe-pro-atlas.html) · [浏览方法索引](references/atlas/index.md)

![六种方法的原创图形示意](docs/atlas.png)

## 试一个具体问题

> 用 `$axe-pro` 给一家修伞老店设计开学季招贴。只有黑墨、纸和一把旧伞。希望路过的学生想到旧伞能修。先给我三个不同的思路，暂时别画。

同样的限制，可以走出不同的方向。

- **让纸张本身被修好。** 在印出的黑伞上留一道裂口，用一道白纸补丁穿过它。
- **给旧伞办学生证。** 姓名叫“小黑”，年级是“大三”，住在“书包左侧袋”。
- **只漏一滴雨。** 满版雨线在伞沿停住，只有一滴落在刚领到的新课本上。

也可以直接要求成稿，或限定修改范围。例如“只改长标题，保留主图、展位号和二维码。对比导出前后，有哪些地方跟着变了？”

## 安装

把 [Release 安装包](https://github.com/gao3jin-ui/axe-pro/releases/tag/v1.5.0) 里的 `axe-pro` 文件夹放进个人 Skill 目录。也可以用 Git 安装到个人目录。

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/gao3jin-ui/axe-pro.git "$HOME/.agents/skills/axe-pro"
```

确认文件层级为 `axe-pro/SKILL.md`。已安装同名版本时先核对目录，避免重复安装或覆盖本地改动。打开新会话，输入 `$axe-pro` 调用。若尚未出现，请重启 Codex 后再检查。

## 视觉方法库

[交互图鉴](https://github.com/gao3jin-ui/axe-pro/releases/download/v1.5.0/axe-pro-atlas.html) 下载后直接在浏览器里打开，可离线筛选、检索和对照阅读。36 条方法按 12 种设计问题组织。每条都列出作品出处、可迁移的动作、新的应用例子、使用边界和验证方法。

| 分册 | 可以从哪里入手 |
|---|---|
| [商业海报](references/atlas/poster.md) | 用品牌轮廓指路，把现场事件变成广告的一部分 |
| [国际平面设计](references/atlas/graphic.md) | 用字的节奏表现声音，为系列留出可替换的部分 |
| [东方当代美学](references/atlas/east.md) | 用书写、地方材料与空间结构形成视觉线索 |
| [品牌包装](references/atlas/pack.md) | 让标签参与取用，让空盒获得第二个用途 |
| [摄影艺术](references/atlas/photo.md) | 通过机位、光影与曝光时间讲述人物关系 |
| [实验性设计](references/atlas/experimental.md) | 用连续纹理的中断、翻页或动作揭示含义 |

## 工具与边界

创意研究、中文排版建议和审稿可单独使用。图像生成、排版制作、视频渲染和设备测试依赖当前环境能使用的工具。图鉴中的示意配色不会成为所有设计的默认风格。

可选的 PNG 检查脚本需要 Python 3 和 Pillow。二维码核对可用 zxing-cpp，macOS 上也可使用本地 Swift 与 Core Image。以下命令在项目根目录运行，替换为你自己的文件路径和允许修改的矩形。

```sh
python3 -m pip install Pillow zxing-cpp
python3 scripts/check_proof.py final.png --size 1080x1440 --qr-source original-qr.png
python3 scripts/check_proof.py edited.png --before original.png --edit 60,120,960,280
```

脚本只读检查单帧 PNG。二维码内容匹配不能证明目标网址有效。像素差异需要在相同渲染条件下比较。更多细节见[复核与定向修订](references/proof.md)。

## 致谢与许可

本项目为社区独立扩展，非 AXE 官方发行版。[原作](https://github.com/axe980828-tech/axe-visual-taste-system/tree/cb0700b2c81920f86e7fae3f86ebf845f697ede7)的四份方法参考原样保留在 [references/axe](references/axe/)，保留 Copyright (c) 2026 AXE 和 [MIT 许可](LICENSE)。

本项目的图鉴使用原创方法示意图。第三方作品、商标及外部页面归各自权利人所有，未随安装包提供。原作资料请查阅各条目列出的来源。
