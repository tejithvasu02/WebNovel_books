# organize_workspace.py
import os
import shutil

ROOT = r"c:\Users\Tejith\Downloads\books web scraping"
NESTED = os.path.join(ROOT, "books web scraping")
GEN_NOVELS = os.path.join(ROOT, "generated_novels")
TOOLS_DIR = os.path.join(ROOT, "tools")
ARCHIVE_DIR = os.path.join(ROOT, "_legacy_archive")
ARCHIVE_SCRIPTS = os.path.join(ARCHIVE_DIR, "build_scripts")
ARCHIVE_TRANSCRIPTS = os.path.join(ARCHIVE_DIR, "transcripts")

print("Starting Workspace Reorganization...")

# 1. Create target directories
os.makedirs(TOOLS_DIR, exist_ok=True)
os.makedirs(ARCHIVE_SCRIPTS, exist_ok=True)
os.makedirs(ARCHIVE_TRANSCRIPTS, exist_ok=True)

# 2. Master story bible already in place
dest_bible = os.path.join(GEN_NOVELS, "HighSchool_DxD_Riser_Phenex", "master_story_bible.md")
if os.path.exists(dest_bible):
    print(f"[✓] Master story bible verified at: {dest_bible}")

# 3. Handle nested folder
if os.path.exists(NESTED):
    # character_manager.py
    nested_cm = os.path.join(NESTED, "character_manager.py")
    if os.path.exists(nested_cm):
        shutil.move(nested_cm, os.path.join(TOOLS_DIR, "character_manager.py"))
        print("[✓] Moved character_manager.py to tools/")

    # novel_generator.py (43KB rich version)
    nested_ng = os.path.join(NESTED, "novel_generator.py")
    if os.path.exists(nested_ng):
        shutil.move(nested_ng, os.path.join(TOOLS_DIR, "novel_generator.py"))
        print("[✓] Moved rich novel_generator.py to tools/")

    # .venv
    nested_venv = os.path.join(NESTED, ".venv")
    root_venv = os.path.join(ROOT, ".venv")
    if os.path.exists(nested_venv) and not os.path.exists(root_venv):
        shutil.move(nested_venv, root_venv)
        print("[✓] Moved .venv to root")

    # nested generated_novels/One_Piece_Iron_Will (redundant partial copy)
    nested_gen = os.path.join(NESTED, "generated_novels")
    if os.path.exists(nested_gen):
        shutil.rmtree(nested_gen, ignore_errors=True)
        print("[✓] Cleaned redundant nested generated_novels")

    # nested __pycache__
    nested_pycache = os.path.join(NESTED, "__pycache__")
    if os.path.exists(nested_pycache):
        shutil.rmtree(nested_pycache, ignore_errors=True)

    # nested api_key.txt
    nested_key = os.path.join(NESTED, "api_key.txt")
    if os.path.exists(nested_key):
        os.remove(nested_key)

    # remove empty nested dir
    try:
        os.rmdir(NESTED)
        print("[✓] Removed redundant nested 'books web scraping' folder")
    except Exception as e:
        print(f"[!] Could not remove nested dir: {e}")

# 4. Move root tools to tools/
for tool_file in ["dataset_collector.py", "master_audit_and_compile.py"]:
    p = os.path.join(ROOT, tool_file)
    if os.path.exists(p):
        shutil.move(p, os.path.join(TOOLS_DIR, tool_file))
        print(f"[✓] Moved {tool_file} to tools/")

# 5. Move root novel_generator.py (19KB old version) to legacy archive
old_root_ng = os.path.join(ROOT, "novel_generator.py")
if os.path.exists(old_root_ng):
    shutil.move(old_root_ng, os.path.join(ARCHIVE_SCRIPTS, "novel_generator_v1_backup.py"))
    print("[✓] Archived old novel_generator.py to _legacy_archive")

# 6. Clean HighSchool_DxD_Riser_Phenex
phenex_dir = os.path.join(GEN_NOVELS, "HighSchool_DxD_Riser_Phenex")
phenex_builds = os.path.join(phenex_dir, "_build_scripts")
os.makedirs(phenex_builds, exist_ok=True)
if os.path.exists(phenex_dir):
    for f in os.listdir(phenex_dir):
        fp = os.path.join(phenex_dir, f)
        if os.path.isfile(fp):
            if f.startswith("build_") or f.startswith("generate_") or f in ["compile_phenex_novel.py", "audit_chapters.py"]:
                shutil.move(fp, os.path.join(phenex_builds, f))
    # clean pycache
    pycache = os.path.join(phenex_dir, "__pycache__")
    if os.path.exists(pycache):
        shutil.rmtree(pycache, ignore_errors=True)
    print("[✓] Organized HighSchool_DxD_Riser_Phenex build scripts")

# 7. Clean One_Piece_x_HighSchool_DxD
op_dxd_dir = os.path.join(GEN_NOVELS, "One_Piece_x_HighSchool_DxD")
op_builds = os.path.join(op_dxd_dir, "_build_scripts")
os.makedirs(op_builds, exist_ok=True)
if os.path.exists(op_dxd_dir):
    for f in os.listdir(op_dxd_dir):
        fp = os.path.join(op_dxd_dir, f)
        if os.path.isfile(fp):
            if f.startswith("build_") or f.startswith("expand_") or f.startswith("enrich_") or f.startswith("audit_") or f.startswith("test_") or f.startswith("check_"):
                shutil.move(fp, os.path.join(op_builds, f))
    # clean pycache
    pycache = os.path.join(op_dxd_dir, "__pycache__")
    if os.path.exists(pycache):
        shutil.rmtree(pycache, ignore_errors=True)
    print("[✓] Organized One_Piece_x_HighSchool_DxD build scripts")

# 8. Archive root transcripts & video notes
transcripts = [
    "transcript_video2.txt",
    "transcript_video2_en.txt",
    "transcript_video2_full.txt",
    "video1_fight_sequence.txt",
    "video2_main_story.txt"
]
for t in transcripts:
    p = os.path.join(ROOT, t)
    if os.path.exists(p):
        shutil.move(p, os.path.join(ARCHIVE_TRANSCRIPTS, t))
        print(f"[✓] Archived transcript: {t}")

# 9. Archive root one-off generation scripts & dumps
for item in os.listdir(ROOT):
    p = os.path.join(ROOT, item)
    if os.path.isfile(p):
        # Don't move top-level documentation, config, or master tools
        if item in ["api_key.txt", "BOOK_RULES.md", "writing_guidelines.md", "README.md", "organize_workspace.py"]:
            continue
        # Move build, audit, dump, enrich, part scripts
        if (item.startswith("build_") or item.startswith("arc1_") or item.startswith("enrich_") or 
            item.startswith("part") or item.startswith("dump_") or item.startswith("inspect_") or 
            item.startswith("audit_") or item.startswith("compile_") or item.startswith("full_build_") or 
            item.startswith("gen_") or item.startswith("generate_") or item.startswith("fix_") or 
            item.startswith("update_") or item.startswith("write_") or item.startswith("count_test") or 
            item.startswith("patch_") or item.startswith("verify_") or item.startswith("apply_") or 
            item.startswith("make_") or item.startswith("chapter_catalog") or item.startswith("chapter_inventory") or 
            item.startswith("chapter_summary_dump") or item.startswith("engine_arc")):
            shutil.move(p, os.path.join(ARCHIVE_SCRIPTS, item))

# 10. Clean root __pycache__
root_pycache = os.path.join(ROOT, "__pycache__")
if os.path.exists(root_pycache):
    shutil.rmtree(root_pycache, ignore_errors=True)

print("\nSUCCESS: Workspace Reorganization Complete!")
