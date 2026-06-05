# 0952F_R3 Existing Workbench Teacher Experience Review Report

## 前置状态

- `0952F_R1=PASS`
- `0952F_R2=VALID_HOLD_EVIDENCE`
- `0952F_R2_R1=PASS`
- `0952F_R2_R2=SMOKE_PASS`
- 前序 final status: `EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_SMOKE_PASS`

## 本轮定位

本轮是 `teacher_manual_experience_review_gate_only`。它不是实现任务，不是 smoke，不调用 provider，不改 backend，不创建 endpoint，不接 memory / Feishu / scoring / export / deploy，也不 seal。

## 教师体验结论

现有工作台已经从“静态注入演示”进入“可被老师操作的小备备课协作台原型”状态。右侧 12 张卡可见、可读、可点击，左侧小备追问有协作感，教师动作可以记录，重生成在未授权 provider 前被阻断。

但它仍不是产品验收通过。下一步应继续做 runtime interaction refinement，而不是直接接 provider 或 seal。

## 像小备的部分

- 左侧小备能继续追问学生基础、材料经验、课时时长和课堂条件。
- 右侧把真实 Agent 输出拆成结构化工作卡，而不是只展示一篇教案。
- 教师可以逐张卡采纳、追问、锁定或暂不采用。
- 卡片包含来源和可编辑字段，形成了工作台感。
- 重生成在未接 provider 前被阻断，边界没有越界。

## 不像小备的部分

- 状态词和按钮文案仍偏工程化。
- 12 张卡同时展开，扫读与滚动成本偏高。
- 小备还没有主动推荐“先处理哪三张卡”。
- 采纳、锁定、暂不采用后的整体状态反馈不足。
- 回填上下文对教师不够直观。
- 尚未接知识库、课堂系统和真实 provider。

## Must Fix Before Provider

1. 将工程化文案改成教师可懂的提示。
2. 明确精修、回填上下文、待确认的教师侧含义和后果。
3. 降低 12 卡同时展开的密度，增加分组、折叠、优先级和当前建议动作。
4. 让采纳、锁定、暂不采用后的状态变化更明显，并支持撤销。
5. 区分本地 Agent 输出卡片和将来真实生成卡片，避免老师误以为已连接实时 AI。

## Must Fix Before Teacher Trial

1. 隐藏 `draft`、`needs_confirmation`、`prototype` 等工程状态词。
2. 将按钮排序改成教师最常用动作优先。
3. 增加首屏摘要和“建议先处理这 3 张卡”的引导。
4. 重生成暂不可用时，用教师语言解释。
5. 处理既有 workbench API/CORS/404/501 噪声，避免教师试用时误判。

## 边界

- `provider_called=false`
- `backend_modified=false`
- `endpoint_created=false`
- `memory_read=false`
- `memory_write=false`
- `feishu_writeback=false`
- `formal_scoring=false`
- `formal_export=false`
- `server_deploy=false`
- `seal_performed=false`
- `seal_allowed=false`

## 产物

- `docs/reviews/existing_workbench_teacher_experience_review_0952F_R3.md`
- `docs/reviews/existing_workbench_teacher_experience_review_0952F_R3.json`
- `docs/reviews/existing_workbench_teacher_action_matrix_0952F_R3.json`
- `docs/audit/existing_workbench_teacher_experience_review_0952F_R3_report.md`
- `docs/audit/existing_workbench_teacher_experience_review_0952F_R3_result.json`
- `scripts/validate_existing_workbench_teacher_experience_review_0952F_R3.py`
- `docs/audit_packages/existing_workbench_teacher_experience_review_0952F_R3_manifest.json`
- `docs/audit_packages/existing_workbench_teacher_experience_review_0952F_R3.zip`

## Final Status

`TEACHER_EXPERIENCE_REVIEW_READY`

## Recommended Next Stage

`0952F_R4_EXISTING_WORKBENCH_RUNTIME_INTERACTION_REFINEMENT`
