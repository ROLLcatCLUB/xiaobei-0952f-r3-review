# 0952F_R3 Existing Workbench Teacher Experience Review

## 结论

`0952F_R3 = TEACHER_EXPERIENCE_REVIEW_READY`

现有工作台已经从“静态注入演示”进入“可被老师操作的小备备课协作台原型”状态。右侧 12 张卡可见、可读、可点击，左侧小备追问有一定协作感，教师动作能进入事件日志，重生成在未接 provider 前被阻断。

但这不是产品验收，也不是 seal。下一步应进入：

`0952F_R4_EXISTING_WORKBENCH_RUNTIME_INTERACTION_REFINEMENT`

## 像小备的部分

- 左侧小备会围绕学生基础、中国画材料经验、课时时长和课堂条件继续追问。
- 右侧不是一篇大教案，而是可操作的结构化备课卡片。
- 每张卡都有来源、摘要和可编辑字段，老师能逐项确认。
- 采纳、追问、锁定、暂不采用等动作已经有协作台雏形。
- 重生成被阻断，没有在未授权阶段假装调用 provider。

## 不像小备的部分

- 状态词和按钮仍有工程味，例如 `draft`、`needs_confirmation`、`regenerate_blocked_prototype`。
- 12 张卡同时展开，扫读和滚动成本偏高。
- 小备还没有主动告诉老师“先处理哪三张卡”。
- 采纳、锁定、暂不采用后的整体状态反馈不足。
- 回填上下文对教师不够直观。
- 仍未接真实知识库、课堂系统和 provider，所以不能判断正式生成质量。

## 评审维度

1. `teacher_first_impression`：可作为原型体验，已有左聊右卡的小备形态。
2. `visible_card_readability`：标题与摘要可读，但卡片密度偏高。
3. `card_density_and_scroll_cost`：需要折叠、分组、优先级和当前推荐卡。
4. `left_chat_followup_value`：有价值，尤其是学生基础和材料经验追问。
5. `teacher_action_clarity`：核心动作清楚，部分动作需教师化。
6. `regenerate_blocking_understandability`：阻断正确，文案需去工程化。
7. `lock_and_accept_workflow`：雏形成立，需要汇总、撤销和解锁。
8. `context_backfill_understandability`：需改成“作为后续修改依据”。
9. `xiaobei_style_fit`：部分像小备，但还未完全形成陪伴式协作。
10. `workbench_loop_readiness`：适合进入 runtime interaction refinement。
11. `must_fix_before_provider`：必须先修教师动作闭环、密度、文案和状态反馈。
12. `must_fix_before_teacher_trial`：必须隐藏工程词、优化首屏和处理既有 API 噪声。

## Must Fix Before Provider

- 把工程化文案改成教师可懂文案。
- 明确“精修 / 回填上下文 / 待确认”的后果。
- 降低 12 卡同时展开造成的密度。
- 加强采纳、锁定、暂不采用后的状态反馈与撤销。
- 区分本地 Agent 输出卡片和将来的真实生成卡片。

## Must Fix Before Teacher Trial

- 隐藏 `draft`、`needs_confirmation`、`prototype` 等状态词。
- 将按钮排序改成教师最常用动作优先。
- 增加“建议先处理这 3 张卡”的首屏引导。
- 重生成不可用时给教师语言解释。
- 处理现有 workbench API/CORS/404/501 噪声，避免试用时造成误判。

## 边界

本轮不调用 provider，不重新生成教案，不修改 backend，不创建 endpoint，不读写 memory，不写 Feishu，不做 scoring/export，不部署 server，不 seal。

## Final Status

`TEACHER_EXPERIENCE_REVIEW_READY`

## Recommended Next Stage

`0952F_R4_EXISTING_WORKBENCH_RUNTIME_INTERACTION_REFINEMENT`
