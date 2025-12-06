import json
import shutil
import tempfile
from pathlib import Path
import zipfile
from engine.analysis.linters import run_linters
from engine.formatters.formatters import run_black_isort
from engine.transformer.transform_manager import run_transforms
from reporting import build_report
from engine.utils.zip_utils import unzip_to_temp, zip_dir
from engine.utils.logger import get_logger

logger = get_logger(__name__)

def run_pipeline(input_zip: str, output_dir: str, keep_workspace: bool = False, dry_run: bool = False):
    inp = Path(input_zip)
    outdir = Path(output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    workspace = unzip_to_temp(str(inp))
    logger.info(f"Workspace created: {workspace}")

    # Pre-analysis
    pre = run_linters(workspace)

    # Format + imports
    run_black_isort(workspace)

    # Apply AST transforms
    transforms_report = run_transforms(workspace, dry_run=dry_run)

    # Post-analysis
    post = run_linters(workspace)

    report = build_report(pre, post, transforms_report)

    report_file = outdir / "refactor_report.json"
    report_file.write_text(json.dumps(report, indent=2))

    out_zip = outdir / f"{inp.stem}_refactored.zip"
    zip_dir(workspace, out_zip)
    logger.info(f"Refactored zip: {out_zip}")

    if not keep_workspace:
        shutil.rmtree(workspace)
    logger.info(f"Report saved to {report_file}")
