@echo off
setlocal
cd /d "%~dp0"

rem Prefer the interpreter selected in the GUI; resolve paths from this project folder.
if "%PYTHON_EXE%"=="" if exist "wotdata\_system\config\python27_path.txt" set /p PYTHON_EXE=<"wotdata\_system\config\python27_path.txt"
if defined PYTHON_EXE if not exist "%PYTHON_EXE%" set "PYTHON_EXE="
if "%PYTHON_EXE%"=="" if exist "C:\Python27\python.exe" set "PYTHON_EXE=C:\Python27\python.exe"
if "%PYTHON_EXE%"=="" (
    echo No saved Python 2.7 interpreter was found. Select python.exe...
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%CD%\include\select_python27.ps1"
    if errorlevel 1 exit /b 1
    if exist "wotdata\_system\config\python27_path.txt" set /p PYTHON_EXE=<"wotdata\_system\config\python27_path.txt"
)
if "%PYTHON_EXE%"=="" (
    echo ERROR: Python 2.7 interpreter is not configured.
    exit /b 1
)

echo Using interpreter:
"%PYTHON_EXE%" -c "import sys; print(sys.executable); print(sys.version); sys.exit(0 if sys.version_info[:2] == (2, 7) else 2)"
if errorlevel 1 (
    echo ERROR: Python 2.7 is required. Set PYTHON_EXE to the exact browser interpreter.
    exit /b 1
)

echo Compiling browser and helper bytecode...
"%PYTHON_EXE%" -c "import py_compile; files=[r'wot_api_browser.py',r'reset_knowledge_base.py',r'include\repl_client.py',r'include\research_workers.py',r'include\run_status.py',r'include\research_exclusions.py',r'include\vfs_inventory_worker.py',r'include\test_vfs_inventory_worker.py',r'include\test_research_workers.py',r'include\research_layers.py',r'include\research_graph.py',r'include\research_progress.py',r'include\test_research_graph.py',r'include\research_plan.py',r'include\research_guidance.py',r'include\knowledge_reset_worker.py',r'include\test_knowledge_reset_worker.py',r'include\knowledge_taxonomy.py',r'include\signature_probe_worker.py',r'include\entity_def_worker.py',r'include\wotdata_store.py',r'include\pkg_scanner.py',r'include\client_res_browser.py',r'include\resource_pipeline.py',r'include\model_catalog_worker.py',r'include\model_viewer_worker.py',r'include\packed_section_worker.py',r'include\model_worker.py',r'include\visual_processed_worker.py',r'include\primitives_processed_worker.py',r'include\dds_worker.py',r'include\pyc_decompiler_worker.py',r'include\static_script_worker.py',r'include\dictionary_worker.py',r'include\test_static_script_worker.py',r'include\decompile_tool.py',r'include\test_decompile_tool.py',r'include\test_resource_copy_worker.py']; [py_compile.compile(p,cfile=p+'c',doraise=True) for p in files]"
if errorlevel 1 (
    echo ERROR: Compilation failed. Use the same Python version required by the WoT client/browser.
    exit /b 1
)

echo Running wotdata storage self-tests...
"%PYTHON_EXE%" "include\test_wotdata_store.py"
if errorlevel 1 (
    echo ERROR: Knowledge-store self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_research_progress.py"
if errorlevel 1 (
    echo ERROR: Unified research layer ledger self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_research_plan.py"
if errorlevel 1 (
    echo ERROR: Ordered research-plan self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_research_graph.py"
if errorlevel 1 (
    echo ERROR: Evidence graph and breadth-first layer self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_vfs_inventory_worker.py"
if errorlevel 1 (
    echo ERROR: REPL VFS breadth-first inventory self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_research_workers.py"
if errorlevel 1 (
    echo ERROR: Live REPL research worker self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_knowledge_taxonomy.py"
if errorlevel 1 (
    echo ERROR: Knowledge taxonomy self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_knowledge_reset_worker.py"
if errorlevel 1 (
    echo ERROR: Clean knowledge reset safety self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_signature_probe_worker.py"
if errorlevel 1 (
    echo ERROR: Native signature parser self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_entity_def_worker.py"
if errorlevel 1 (
    echo ERROR: Entity definition and registry parser self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_repl_client.py"
if errorlevel 1 (
    echo ERROR: REPL transport self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_pkg_scanner.py"
if errorlevel 1 (
    echo ERROR: PKG scanner self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_client_map_worker.py"
if errorlevel 1 (
    echo ERROR: Client map and selective extraction self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_resource_pipeline.py"
if errorlevel 1 (
    echo ERROR: Resource extraction, decoding and persistence self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_resource_copy_worker.py"
if errorlevel 1 (
    echo ERROR: Selective resource extraction and replacement self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_model_viewer_worker.py"
if errorlevel 1 (
    echo ERROR: Model Viewer / Extractor safety self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_config.py"
if errorlevel 1 (
    echo ERROR: Configuration consistency self-test failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_dictionary_worker.py"
if errorlevel 1 (
    echo ERROR: Client dictionary self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_static_script_worker.py"
if errorlevel 1 (
    echo ERROR: Static script analysis and bytecode inventory self-tests failed.
    exit /b 1
)

"%PYTHON_EXE%" "include\test_decompile_tool.py"
if errorlevel 1 (
    echo ERROR: Batch .pyc decompiler tool self-tests failed.
    exit /b 1
)

echo SUCCESS: Browser and scan workers compiled; storage, live layer ledger, research plan, evidence graph, VFS inventory, taxonomy, clean reset, signature parser, entity contracts, REPL, PKG scanner, client map, resource pipeline, resource copy, configuration, dictionary, static script and batch decompiler self-tests passed.
echo Start the browser and connect to the already-running client before scanning.
exit /b 0
