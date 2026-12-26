<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/HuaHua-Technophile/workbuddy-task-manager@main/skills/workbuddy-task-manager/assets/banner-1280-pil.png"
       width="100%" alt="WorkBuddy Task Manager，本地任务整理与分组迁移">
</p>

<h1 align="center"><a name="workbuddy-任务管理"></a><a name="-workbuddy-任务管理"></a>🧰 WorkBuddy 任务管理</h1>

<div align="center">
  <a href="#guide-2"><img alt="Windows" src="https://img.shields.io/badge/Windows-6252ac?style=flat-square"></a>
  <a href="#guide-8"><img alt="Python 3.9+" src="https://img.shields.io/badge/Python%203.9%2B-087c90?style=flat-square"></a>
  <a href="#guide-3"><img alt="WorkBuddy" src="https://img.shields.io/badge/WorkBuddy-7250bd?style=flat-square"></a>
</div>

<div align="center">

**把 WorkBuddy 的旧任务变成好找的档案。** 选几条会话导出，按实际完成的工作拟标题，预览后再写回。需要换分组时，可以连同任务文件、记忆和产出一起迁移。

</div>

<p align="center">
  <a href="#先改一条标题">改一条标题</a> · <a href="#迁移任务">换分组</a> · <a href="#备份和回滚">备份与回滚</a>
  <br>
  <a href="https://huahua-technophile.github.io/workbuddy-task-manager/">项目站点</a> · <a href="https://github.com/HuaHua-Technophile/workbuddy-task-manager/releases/tag/v1.5.0">发行版 v1.5.0</a> · <a href="https://skillhub.cn/skills/user_3c4d2464/workbuddy-task-manager">SkillHub</a>
</p>

<div align="center">

**Windows · Python 3.9+ · MIT** · [源码更新记录](skills/workbuddy-task-manager/CHANGELOG.md)

</div>

<p align="center">
  <a href="https://cdn.jsdelivr.net/gh/HuaHua-Technophile/workbuddy-task-manager@main/docs/showcase/rename-preview.png"><img src="https://cdn.jsdelivr.net/gh/HuaHua-Technophile/workbuddy-task-manager@main/docs/showcase/rename-preview.png" width="1000" alt="虚构任务的三步改名演练。导出一条，预览时 `applied` 为 `false`，选择写回后 applied 为 true，并检查数据库、JSONL 和侧栏。"></a>
  <br><sub>一次改名的前后 · 使用 1.6.0 源码和虚构测试数据 · 点击查看原图</sub>
</p>

| 阶段 | 在哪里确认 |
| --- | --- |
| **先看计划** | 预览 JSON 的 `applied` 为 `false`。 |
| **选择写回** | 核对数据库、任务 JSONL 和侧栏。 |
| **需要恢复** | 使用原批次留存的备份和回滚清单。 |

<a name="先决定要做哪件事"></a>

## 🧭 先决定要做哪件事

| 你要做的事 | 入口 |
| --- | --- |
| 找任务或确认分组 | [任务和分组](#检查任务和分组) |
| 按实际交付结果改名 | [改一条标题](#先改一条标题) |
| 移动任务及文件 | [迁移任务](#迁移任务) |
| 备份数据库或恢复迁移 | [备份和回滚](#备份和回滚) |

<a name="安装"></a>

<a name="guide-2"></a>

## 📦 安装

技能由一个目录和 Python 标准库脚本组成，无需下载 Python 依赖。管理本机任务需要已产生任务的 Windows 版 WorkBuddy，以及对应数据目录的权限。

- **下载发行包**。前往 [GitHub Releases](https://github.com/HuaHua-Technophile/workbuddy-task-manager/releases/tag/v1.5.0)。`-dir` 包解压后有一个技能子目录，`-root` 包解压后直接得到 `SKILL.md` 等文件。WorkBuddy 和 Qoder 的平台上传用 `-dir` 包。手动安装时，最终应能在宿主技能目录下找到 `workbuddy-task-manager/SKILL.md`。具体安装路径见[安装参考](skills/workbuddy-task-manager/references/install.md)。
- **从源码安装**。克隆仓库后，在根目录运行 `python install.py`，默认放在 `~/.workbuddy/skills` 下。可以用 `--to` 指定宿主技能根目录，或用 `--targets all` 同时复制到 WorkBuddy、Qoder 和 `.agents` 的技能目录。技能的宿主与它整理的数据是两回事，目标仍是 WorkBuddy 数据。

~~~powershell
git clone https://github.com/HuaHua-Technophile/workbuddy-task-manager.git
cd workbuddy-task-manager
python install.py
python install.py --to "$HOME/.qoder/skills"
# 或用 python install.py --targets all 一并安装
~~~

手动安装时也可以直接复制仓库里的 `skills/workbuddy-task-manager` 目录。到安装目录运行 `python scripts/workbuddy_tasks.py --version`，核对实际安装版。GitHub 当前发行包为 **1.5.0**，默认分支脚本为 **1.6.0**。下文演练用 1.6.0。短 ID 导入、统一 JSON 输出、回滚时默认检查应用进程均为 1.6.0 的行为。使用发行包时，以[该版本的文档](https://github.com/HuaHua-Technophile/workbuddy-task-manager/blob/v1.5.0/README.md)为准。

<a name="检查任务和分组"></a>

<a name="guide-3"></a>

## 🔎 检查任务和分组

在已安装的技能目录运行以下命令。先看体检，再筛选到目标任务，避免把整库导出给 Agent。

~~~powershell
python scripts/workbuddy_tasks.py doctor
python scripts/workbuddy_tasks.py list --keyword "手册" --limit 20
python scripts/workbuddy_tasks.py groups
~~~

`doctor` 检查数据库、WAL、表结构、进程、任务文件、项目目录一致性、空目录、侧栏快照、标题一致性和备份。要逐条核查 JSONL 中最后写入的标题，用 `doctor --deep`。用 `list --all-users` 查看账号归属，或把 `--user-id` 放在子命令前限制账号。选中任务后用 `show <完整任务 ID>` 核对。

<a name="先改一条标题"></a>

## ✍️ 先改一条标题

拿一条虚构的任务练习。原要求是「请合并文档和记录」，任务最终把春季产品手册合并成一版，并复核了中文发布清单。改名时保留这两个已完成的动作。

| 原标题 | 新标题示例 |
| --- | --- |
| 请合并文档和记录 | `[内容] 合并春季产品手册并复核中文发布清单` |

演练中的导出、预览和写回结果可与[首屏原图](https://cdn.jsdelivr.net/gh/HuaHua-Technophile/workbuddy-task-manager@main/docs/showcase/rename-preview.png)对照。

上图取自 1.6.0 的虚构任务演练，整理了实际 CLI 返回的字段。演练请使用独立的测试库和工作目录。若使用复制的数据库，还要检查其中的 `cwd`、记忆及产出路径，确保它们也在测试目录里。下面的测试目录和 ID 都是示例。仓库的[临时库测试](skills/workbuddy-task-manager/tests/test_workbuddy_tasks.py)包含建库和准备任务文件的代码，可以从这里看夹具结构。

1. **限定导出的任务。** 在完成测试库的 `list` 后，把选中的完整 ID 传给 `--ids`。导出文件留在指定的本机目录，包含对话正文、账号标识和工作目录。交给 Agent 前先确认本机路径和正文适合发送给所用的服务。

   ~~~powershell
   python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" rename --export --ids "11111111-1111-4111-8111-111111111111" --out ./wb-exp
   ~~~

2. **把拟好的标题写入 `./wb-exp/titles.json`。** 可以交给 Agent 读该次导出的任务文本，按实际完成结果起名。核对新标题是否具体，以及提案里的 ID 是否对应刚才选中的任务。

   ~~~json
   [
     {
       "sid": "11111111-1111-4111-8111-111111111111",
       "new_title": "合并春季产品手册并复核中文发布清单",
       "category": "内容"
     }
   ]
   ~~~

3. **先确认计划，再写入。** 第一个命令只预览。逐条核对 JSON 的 `plan` 中的 `session_id`、`old_custom_title`（为空时看 `old_title`）和 `title`，确认完整 ID、现用标题和新标题后再执行第二个命令。

   ~~~powershell
   python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" rename --import ./wb-exp/titles.json --json
   python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" rename --import ./wb-exp/titles.json --apply --backup-dir ./wb-backup/rename
   ~~~

4. **核对结果。** 新标题会写入 SQLite 记录、任务 JSONL 以及适用的侧栏快照。运行结果为 `verify_failed`、`failed` 或 `skipped` 时，先从备份清单与逐项结果定位原因。写入失败时，程序会尽力还原已写入的数据，并列出恢复成功的部分。

`sid` 可以写成 `session_id`。1.6.0 接受完整 UUID 或唯一前缀，前缀撞车会列为失败。默认标题长 **20–30 个字符**，分类前缀和空格计入。若给出 `category`，脚本会为未带前缀的标题补上 `[分类]`。可用 `--min-title-len` 和 `--max-title-len` 在 10–30 范围内调整规则。更多示例见 [titles.example.json](skills/workbuddy-task-manager/examples/titles.example.json)。

<details>
<summary>成批整理时再启用分片</summary>

先用 `list` 核对范围，随后给 `rename --export` 加 `--shards 6`。脚本按对话文本长度分配各片，方便几位 Agent 分别处理。把提案合并为一个 `titles.json`，复查同一任务是否重复出现，再按上一节预览与确认。筛选可用 `--ids`、`--keyword`、`--cwd`、`--since`、`--area` 和 `--limit`。

需要把汇总交给脚本解析时，默认分支 1.6.0 的 `--json` 会在 stdout 输出一份 JSON。对象形状的结果包含 `warnings`。保持数组形状的 `list`、`find`、`spaces` 和 `backup --list` 把告警送到 stderr。遇到命令级错误时，JSON 中可读到 `error` 和 `exit`。细节见[重命名说明](skills/workbuddy-task-manager/references/rename-classify.md)。

</details>

<a name="迁移任务"></a>

## 📂 迁移任务

迁移前先用 `groups` 和 `show` 核对目标分组及完整任务 ID。**`move` 会立即执行**。如果只是练习，指向隔离的测试库，确保任务源和目标目录都属于该测试。

WorkBuddy 按任务的 `cwd` 找正文。迁移会更新归属、同步任务 JSONL 和同名子目录、处理侧栏快照。默认还会同步由该任务写入的记忆和可匹配的工作区产出。对于已迁移且适合留链接的产出，原路径可保留硬链接，便于历史记录继续访问。

| 要搬哪些数据 | 选项 |
| --- | --- |
| 归属、任务文件、记忆及产出 | 默认模式 |
| 归属和任务文件，记忆及产出留在原处 | `--metadata-only` |
| 归属、任务文件与记忆，跳过产出 | `--no-artifacts` |
| 按已有目录新建分组 | `--create-group` |
| 允许在新路径同时创建目录 | `--create-group --allow-missing` |

下面演示把同一条虚构任务从分组 A 移入 B。保留输出中的 `batch.json` 路径，随后用 `show` 核对归属，并查看目标目录的记忆和产出。

~~~powershell
python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" move --task "11111111-1111-4111-8111-111111111111" --to "C:/WB-fixture/work/B" --backup-dir ./wb-backup/move
~~~

搬空的源项目目录会被清理，目录清单记在本次 `batch.json`。要保留空目录，可加 `--keep-orphans`。批次中每条任务都有结果，可按清单核对成功、跳过和失败的项。

<a name="备份和回滚"></a>

## ↩️ 备份和回滚

- **独立数据库备份。** `backup` 生成一致的 SQLite 单文件快照和 `meta.json`，默认保留最近 10 份。可用 `backup --list` 找到之前生成的备份。数据库快照只含数据库数据，工作区的记忆、产出和任务文件由对应操作的备份与清单管理。
- **迁移前后。** `move` 创建迁移备份和每条任务的 manifest。用 `rollback --manifest` 恢复指定项，或使用迁移输出的 `batch.json` 恢复整批。当前源码先校验 manifest 引用的路径，然后逆序恢复；随批次创建且已经没有任务引用的分组也会回滚。
- **重命名备份。** `rename --import --apply` 保留写回前的数据库、JSONL 和侧栏快照，记录 `rename-manifest.json`。这个清单用于定位重命名备份与写回结果。上面的 `rollback` 命令读取迁移清单。

~~~powershell
python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" backup --backup-dir ./wb-backup/db
python scripts/workbuddy_tasks.py --workbuddy-home "C:/WB-fixture/home" rollback --batch "替换为本次 move 输出的 batch.json 路径"
~~~

真实环境写入前可以给改名或迁移加 `--require-closed`，使应用运行时退出码为 3。1.6.0 对真实库的迁移回滚默认采用这项检查，此默认进程检查针对真实数据目录。脚本只处理 Windows 设备上的本地任务。任务正文、搜索索引、云端和其他设备不在操作范围内。

<a name="命令速查"></a>

## ⌨️ 命令速查

| 命令 | 看什么或改变什么 |
| --- | --- |
| `doctor` / `doctor --deep` | 查看库、文件、快照及最近备份的健康状况 |
| `find` / `show` / `list` / `groups` | 查询任务和分组 |
| `rename --export` | 导出选中的历史与可选分片 |
| `rename --import` | 查看拟写入的标题，添加 `--apply` 才改任务 |
| `move` | 调整任务归属和文件位置，保存迁移清单 |
| `backup` / `backup --list` | 生成数据库快照或查看已有快照 |
| `rollback --batch` / `rollback --manifest` | 用迁移清单恢复整批或指定项目 |

<a name="源码校验与发布"></a>

<a name="guide-8"></a>

## 🛠️ 源码、校验与发布

| 想了解的细节 | 入口 |
| --- | --- |
| 技能流程和完整参数 | [SKILL.md](skills/workbuddy-task-manager/SKILL.md) |
| 数据布局、路径、标题写入和 SQL | [WorkBuddy 数据参考](skills/workbuddy-task-manager/references/workbuddy-storage.md) |
| 两步式改名、分片和 Agent 提示模板 | [改名与分类](skills/workbuddy-task-manager/references/rename-classify.md) |
| 作者整理的改名案例 | [案例笔记](skills/workbuddy-task-manager/references/cases.md) |
| CLI 和隔离测试夹具 | [Python 脚本](skills/workbuddy-task-manager/scripts/workbuddy_tasks.py) · [测试](skills/workbuddy-task-manager/tests/test_workbuddy_tasks.py) |
| 三端安装、发行渠道和维护记录 | [安装](skills/workbuddy-task-manager/references/install.md) · [发布](skills/workbuddy-task-manager/PUBLISHING.md) · [版本记录](skills/workbuddy-task-manager/CHANGELOG.md) |

在仓库根目录可以运行下列命令。测试会在临时目录创建 SQLite、任务 JSONL、侧栏快照、记忆和产出夹具，共 26 项。若未安装 PyYAML，会跳过使用该库做严格语法解析的一项。

~~~powershell
python -m unittest discover -s skills/workbuddy-task-manager/tests -v
~~~

GitHub 推送 `v*` tag 后，[发布工作流](.github/workflows/release.yml)校验版本、打包并发 GitHub Release。配置相应发布凭据的工作流可同步 SkillHub。[WorkBuddy 开放平台](https://open.workbuddy.cn)的提交方式见[维护文档](skills/workbuddy-task-manager/PUBLISHING.md)。

[MIT License](LICENSE)
