#!/usr/bin/env python3
import argparse
import json
import sys
import zipfile
from pathlib import Path


STAGE = "0952F_R3_EXISTING_WORKBENCH_TEACHER_EXPERIENCE_REVIEW"
FINAL_STATUSES = {"TEACHER_EXPERIENCE_REVIEW_READY", "TEACHER_EXPERIENCE_REWORK_REQUIRED"}
NEXT_STAGES = {
    "0952F_R4_EXISTING_WORKBENCH_RUNTIME_INTERACTION_REFINEMENT",
    "0952G_PROVIDER_BACKED_RUNTIME_CONTROL_GATE",
    "0952F_R3_R1_TEACHER_EXPERIENCE_REWORK",
    "HOLD_FOR_PRODUCT_DECISION",
}
ZIP_REL = Path("docs/audit_packages/existing_workbench_teacher_experience_review_0952F_R3.zip")
MANIFEST_REL = Path("docs/audit_packages/existing_workbench_teacher_experience_review_0952F_R3_manifest.json")
REVIEW_MD_REL = Path("docs/reviews/existing_workbench_teacher_experience_review_0952F_R3.md")
REVIEW_JSON_REL = Path("docs/reviews/existing_workbench_teacher_experience_review_0952F_R3.json")
ACTION_MATRIX_REL = Path("docs/reviews/existing_workbench_teacher_action_matrix_0952F_R3.json")
REPORT_REL = Path("docs/audit/existing_workbench_teacher_experience_review_0952F_R3_report.md")
RESULT_REL = Path("docs/audit/existing_workbench_teacher_experience_review_0952F_R3_result.json")


REQUIRED_DIMENSIONS = {
    "teacher_first_impression",
    "visible_card_readability",
    "card_density_and_scroll_cost",
    "left_chat_followup_value",
    "teacher_action_clarity",
    "regenerate_blocking_understandability",
    "lock_and_accept_workflow",
    "context_backfill_understandability",
    "xiaobei_style_fit",
    "workbench_loop_readiness",
    "must_fix_before_provider",
    "must_fix_before_teacher_trial",
}


def fail(message):
    print(f"FAIL: {message}")
    sys.exit(1)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot parse JSON {path}: {exc}")


def require(value, expected, label):
    if value != expected:
        fail(f"{label} expected {expected!r}, got {value!r}")


def forbidden_zip_entry(entry):
    blocked_prefixes = (
        "frontend/",
        "backend/",
        "provider/",
        "memory/",
        "endpoint/",
        "server/",
        ".env",
    )
    return entry.startswith(blocked_prefixes) or "token" in entry.lower() or "secret" in entry.lower()


def zip_entries_are_safe(entries):
    for entry in entries:
        p = Path(entry)
        if "\\" in entry:
            fail(f"zip entry contains backslash: {entry}")
        if p.is_absolute() or entry.startswith("/"):
            fail(f"zip entry is absolute: {entry}")
        if ".." in p.parts:
            fail(f"zip entry contains parent traversal: {entry}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    required_files = [REVIEW_MD_REL, REVIEW_JSON_REL, ACTION_MATRIX_REL, REPORT_REL, RESULT_REL, MANIFEST_REL]
    for rel in required_files:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")

    review = load_json(root / REVIEW_JSON_REL)
    matrix = load_json(root / ACTION_MATRIX_REL)
    result = load_json(root / RESULT_REL)
    manifest = load_json(root / MANIFEST_REL)

    require(result.get("stage_id"), STAGE, "result.stage_id")
    require(result.get("stage_type"), "teacher_manual_experience_review_gate_only", "result.stage_type")
    require(result.get("previous_status"), "EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_SMOKE_PASS", "result.previous_status")
    require(review.get("stage_id"), STAGE, "review.stage_id")
    require(review.get("stage_type"), "teacher_manual_experience_review_gate_only", "review.stage_type")

    dimensions = set((review.get("review_dimensions") or {}).keys())
    missing = REQUIRED_DIMENSIONS - dimensions
    if missing:
        fail(f"missing review dimensions: {sorted(missing)}")

    true_fields = [
        "component_grid_visible_cards_confirmed",
        "teacher_experience_review_created",
        "teacher_action_matrix_created",
        "xiaobei_style_reviewed",
        "workbench_loop_reviewed",
        "manual_decision_required",
    ]
    for field in true_fields:
        require(result.get(field), True, field)

    false_fields = [
        "provider_called",
        "backend_modified",
        "endpoint_created",
        "memory_read",
        "memory_write",
        "feishu_writeback",
        "formal_scoring",
        "formal_export",
        "server_deploy",
        "seal_performed",
        "seal_allowed",
    ]
    for field in false_fields:
        require(result.get(field), False, field)
        require(review.get(field), False, f"review.{field}")

    if result.get("final_status") not in FINAL_STATUSES:
        fail("invalid result.final_status")
    if result.get("recommended_next_stage") not in NEXT_STAGES:
        fail("invalid result.recommended_next_stage")
    if review.get("final_status") != result.get("final_status"):
        fail("review/result final_status mismatch")
    if review.get("recommended_next_stage") != result.get("recommended_next_stage"):
        fail("review/result recommended_next_stage mismatch")

    if not (result.get("must_fix_before_provider") and result.get("must_fix_before_teacher_trial")):
        fail("must-fix lists must not be empty")
    if not (result.get("xiaobei_like_parts") and result.get("not_xiaobei_like_parts")):
        fail("xiaobei like/not-like lists must not be empty")
    if len(matrix.get("action_matrix") or []) < 8:
        fail("teacher action matrix must contain at least 8 actions")

    zip_path = root / ZIP_REL
    if zip_path.exists():
        with zipfile.ZipFile(zip_path, "r") as zf:
            entries = zf.namelist()
        zip_entries_are_safe(entries)
        for entry in entries:
            if forbidden_zip_entry(entry):
                fail(f"zip contains forbidden entry: {entry}")
        manifest_entries = manifest.get("entries") or []
        manifest_set = set(manifest_entries)
        zip_set = set(entries)
        if manifest_set != zip_set:
            fail(f"manifest/zip mismatch: manifest_minus_zip={sorted(manifest_set - zip_set)}, zip_minus_manifest={sorted(zip_set - manifest_set)}")
        require(len(entries), manifest.get("zip_entry_count"), "zip_entry_count")

    print("ALL_0952F_R3_EXISTING_WORKBENCH_TEACHER_EXPERIENCE_REVIEW_CHECKS_OK")
    print(f"FINAL_STATUS={result.get('final_status')}")
    print(f"RECOMMENDED_NEXT_STAGE={result.get('recommended_next_stage')}")


if __name__ == "__main__":
    main()
