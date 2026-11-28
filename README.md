# 论文写作去 AI 味提示词 / De-AI Academic Writing Prompts

一套分层加载的提示词卡片，让 AI 以“协作者 + 审稿人”身份辅助论文写作，而不是代笔生成流畅空话。

A set of layered prompt cards that make AI act as a collaborator and reviewer for academic writing, not a ghostwriter producing fluent filler.

## 项目目标 / Goal

减少模板化表达、空洞论证和不属于作者的语言习惯，改善论文表达的真实性与可读性。

Reduce templated phrasing, empty argumentation, and language habits that do not belong to the author, improving the authenticity and readability of academic prose.

**它不是 AI 检测规避工具。** 唯一总判据是“删掉后论证链、限定条件、证据关系或必要读者导航是否受损”，不是“像不像 AI 写的”表层标签。

**It is not a tool for evading AI detectors.** The single governing test asks whether removing a sentence damages the argument chain, a qualifying condition, an evidence link, or necessary reader navigation. It does not ask whether the text "sounds like AI."

## 边界 / Boundaries

- 不保证论文事实正确、引用真实、数据可靠或达到期刊录用标准。
- 不生成文献条目、作者、年份、卷期页码、DOI、样本量、系数、p 值、实验细节。
- 作者负责原始材料核验、学术判断与最终定稿。
- 所有 `[待核]` / 待裁编号由作者回原件补齐或裁定；AI 不得自行关闭。
- 模式 E（文献检索）默认关闭，须每轮明确授权；检索所得不等于已确认引用。

- No guarantee of factual correctness, genuine citations, reliable data, or journal acceptance.
- No fabrication of references, authors, years, volume/issue/pages, DOIs, sample sizes, coefficients, p-values, or experimental details.
- The author remains responsible for verifying source materials, academic judgement, and the final manuscript.
- Every `[待核]` flag and pending decision ID is resolved by the author against original materials; AI may not close them.
- Mode E (literature search) is off by default and requires explicit per-turn authorization; search results are not confirmed citations.

## 快速开始 / Quick Start

每轮把下列卡片粘进对话，其余按需加载。引用目标必须在本轮已加载内容内；每条规则的唯一全文位置见 §0。

Paste the following cards into each turn; load the rest on demand. Every cross-reference target must be present in the current context. See §0 for the single authoritative location of each rule.

| 任务 / Task | 本轮粘贴 / Paste |
|---|---|
| 每轮基础 / Base (every turn) | §1 核心宪法 + §2 论文状态卡 + §4.0 契约 |
| A 草稿体检 / Draft check | 基础 + 模式 A + §7 |
| B 反方审稿 / Adversarial review | 基础 + 模式 B |
| C 结构审计 / Argument audit | 基础 + 模式 C |
| D1 定向改写 / Targeted rewrite | 基础 + 模式 D1 + §3 |
| D2 新段落起草 / New paragraph | 基础 + 模式 D2 + §3（涉样稿时加 §6） |
| E 文献检索 / Literature search | 基础 + 模式 E + §5；须本轮明确写“启用模式 E” |

状态卡只填核心区即可开工；某字段是本轮任务的必要条件时（例如模式 C 需要研究问题与核心主张），只暂停受影响部分，不自行补全或猜测。

The state card can be started with only the core block. When a field is a prerequisite for the current task (e.g. Mode C requires a research question and core claim), pause only the affected part; never guess or fill it in.

每轮交付末尾必须附**对账块**与**轮次交接块**：前者记录本轮新增／关闭／放弃的待裁项，后者记录改动位置、编号变动与受影响论点，供下一轮续接。作者据对账块更新状态卡。编号从状态卡“下一个可用编号”读取；该字段缺失时本轮用临时编号 T###，由作者回填正式编号后才可关闭。

Every turn must end with a **reconciliation block** and a **handoff block**: the first lists pending items added, closed, or abandoned this turn; the second records changed locations, ID changes, and affected claims so the next turn can continue. The author updates the state card from the reconciliation block. IDs come from the state card's "next available ID" field; if absent, use temporary IDs T### this turn and close them only after the author assigns official IDs.

## 模式一览 / Modes

| 模式 / Mode | 性质 / Nature | 核心问题 / Core question |
|---|---|---|
| A 草稿体检 / Draft check | 只诊断 / Diagnose only | 哪些句子删掉无损、属于删除候选？/ Which sentences are deletion candidates? |
| B 反方审稿 / Adversarial review | 外部挑战 / External challenge | 最强反对意见是什么？/ What is the strongest objection? |
| C 结构审计 / Argument audit | 内部检验 / Internal check | 论证本身是否成立？/ Does the argument hold? |
| D1 定向改写 / Targeted rewrite | 指定范围 / Scoped | 最小必要修改是什么？/ What is the minimal necessary edit? |
| D2 新段落起草 / New paragraph | 指定插入位置 / Scoped insertion | 新段落如何服务论点链？/ How does the new paragraph serve the argument? |
| E 文献检索 / Literature search | 可选、默认关闭 / Optional, off by default | 找到了哪些候选、核到哪一步？/ Which candidates were found and how far verified? |

## 示例与测试 / Examples and Tests

- `examples/`：A、C、D1、D2 四种模式的输入与预期输出示例。/ Input and expected-output samples for modes A, C, D1, D2.
- `tests/cases.md`：回归用例与验收标准；修改 §1、§3、§4 后应复跑，实际输出需真实运行后填写。/ Regression cases and acceptance criteria; rerun after editing §1, §3, or §4. Actual outputs must be filled in after real runs.

## 许可 / License

Apache-2.0，见 `LICENSE` 与 `NOTICE`。/ Apache-2.0, see `LICENSE` and `NOTICE`.
