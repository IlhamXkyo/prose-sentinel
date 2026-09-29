"""Command-line interface for Prose Sentinel.

Provides stylometric rhythm analysis, editorial linting, and formatting diagnostics.
"""

import argparse
import glob
import logging
import os
import sys
import traceback
from pathlib import Path
from typing import List, Tuple

from sentinel import __version__
from sentinel.analyzer import analyze_text
from sentinel.config import settings
from sentinel.fixer import repair_dashes
from sentinel.reporter import render_terminal_report, render_json_report, supports_color, describe_cv

logger = logging.getLogger("sentinel")


def setup_logging(verbose: bool = False, debug: bool = False, quiet: bool = False) -> None:
    """Configures stdlib logging with level and stderr output."""
    level = logging.WARNING
    if debug:
        level = logging.DEBUG
    elif verbose:
        level = logging.INFO
    elif quiet:
        level = logging.ERROR

    handler = logging.StreamHandler(sys.stderr)
    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    handler.setFormatter(formatter)

    logger.setLevel(level)
    logger.handlers.clear()
    logger.addHandler(handler)


def is_binary_file(path: Path) -> bool:
    """Checks if a file contains null bytes in its initial chunk."""
    try:
        with open(path, "rb") as f:
            chunk = f.read(8192)
            return b"\x00" in chunk
    except OSError:
        return False


def read_file_safely(path: Path) -> Tuple[str, str | None]:
    """Reads text content handling size limits, encodings, and binary checks."""
    if not path.is_file():
        return "", f"File not found: {path}"

    try:
        size = path.stat().st_size
        max_bytes = settings.max_file_size_bytes
        if size > max_bytes:
            return "", f"File exceeds maximum size limit ({size} > {max_bytes} bytes): {path}"

        if is_binary_file(path):
            return "", f"Cannot process binary file: {path}"

        # Attempt UTF-8 with BOM first, then UTF-8, then fallback to latin-1
        try:
            return path.read_text(encoding="utf-8-sig"), None
        except UnicodeDecodeError:
            logger.info("UTF-8 decoding failed for %s, falling back to latin-1", path)
            return path.read_text(encoding="latin-1"), None
    except PermissionError:
        return "", f"Permission denied reading file: {path}"
    except OSError as e:
        return "", f"Operating system error reading file {path}: {e}"


def process_content(
    content: str,
    source_name: str,
    args: argparse.Namespace,
    color_enabled: bool,
    mode: str = "all"
) -> int:
    """Runs fixing and analysis pipeline on a single text payload."""
    logger.info("Analyzing content from: %s", source_name)
    logger.debug("Content details for %s: %d characters", source_name, len(content))

    if args.fix:
        repaired, records = repair_dashes(content)
        logger.info("Applied fixes to %s: %d violations repaired", source_name, len(records))

        if args.output:
            out_path = Path(args.output)
            try:
                out_path.write_text(repaired, encoding="utf-8")
                if not args.json:
                    print(f"[FIXED] Repaired {len(records)} dash/typography issues -> saved to {out_path}")
            except OSError as e:
                logger.error("Failed to write fixed output to %s: %s", out_path, e)
                return 1
        elif source_name != "<stdin>" and not args.stdout:
            try:
                Path(source_name).write_text(repaired, encoding="utf-8")
                if not args.json:
                    print(f"[FIXED] Repaired {len(records)} dash/typography issues in place -> {source_name}")
            except OSError as e:
                logger.error("Failed to write fixed content in place to %s: %s", source_name, e)
                return 1
        else:
            sys.stdout.write(repaired)
            return 0

        content = repaired

    result = analyze_text(content)
    logger.info(
        "Analysis complete for %s: confidence=%s, cv=%.3f",
        source_name,
        result.confidence,
        result.burstiness_cv
    )
    logger.debug(
        "Detailed metrics for %s: sentences=%d, words=%d, cv=%.3f",
        source_name,
        result.total_sentences,
        result.total_words,
        result.burstiness_cv
    )

    if args.json:
        # Pure JSON output to stdout for pipe-friendliness
        sys.stdout.write(render_json_report(result, source_name) + "\n")
    elif args.quiet:
        print(f"{source_name}: {result.confidence} (CV: {result.burstiness_cv:.2f} - {describe_cv(result.burstiness_cv)})")
    else:
        print(render_terminal_report(result, source_name, color_enabled))
        print("")

    return 0


def expand_paths(path_patterns: List[str]) -> List[Path]:
    """Expands list of files, directories, and glob patterns into sorted file paths."""
    matched_files = []
    for pattern in path_patterns:
        p = Path(pattern)
        if p.is_dir():
            matched_files.extend(p.glob("**/*.md"))
            matched_files.extend(p.glob("**/*.txt"))
        elif p.is_file():
            matched_files.append(p)
        else:
            globbed = glob.glob(pattern, recursive=True)
            for g in globbed:
                gp = Path(g)
                if gp.is_file():
                    matched_files.append(gp)
    return sorted(list(set(matched_files)))


class SentinelArgumentParser(argparse.ArgumentParser):
    """Custom parser ensuring consistent error messages and exit code 2 for CLI argument errors."""
    def error(self, message: str):
        sys.stderr.write(f"sentinel error: {message}\n")
        sys.exit(2)


def build_parser() -> argparse.ArgumentParser:
    parser = SentinelArgumentParser(
        prog="sentinel",
        description="ProseSentinel: CLI Prose Style Anomaly Analysis & Editorial Linting."
    )
    parser.add_argument("paths", nargs="*", help="File, glob pattern, or directory to inspect.")
    parser.add_argument("--stdin", action="store_true", help="Read input text directly from STDIN.")
    parser.add_argument("--fix", action="store_true", help="Automatically repair em/en dashes and whitespace.")
    parser.add_argument("-o", "--output", help="Output file path when using --fix.")
    parser.add_argument("--stdout", action="store_true", help="Print fixed text to stdout instead of in-place.")
    parser.add_argument("--json", action="store_true", help="Output audit results in JSON format.")
    parser.add_argument("-q", "--quiet", action="store_true", help="Quiet mode: display only concise score summary without full report.")
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI color codes.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose informational logging.")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging and show full stack traces.")
    parser.add_argument("-V", "--version", action="version", version=f"ProseSentinel v{__version__}")
    return parser


def main() -> int:
    raw_args = sys.argv[1:]
    mode = "all"
    if raw_args and raw_args[0] in ["audit", "style"]:
        mode = raw_args[0]
        raw_args = raw_args[1:]

    parser = build_parser()
    args = parser.parse_args(raw_args)

    setup_logging(verbose=args.verbose, debug=args.debug, quiet=args.quiet)
    color_enabled = supports_color() and not args.no_color

    try:
        # Check if STDIN was requested via flag or '-' positional argument
        read_from_stdin = args.stdin or ("-" in args.paths)

        if read_from_stdin:
            try:
                content = sys.stdin.read()
            except UnicodeDecodeError:
                logger.error("Failed to decode input from STDIN as UTF-8")
                return 1
            except Exception as e:
                if args.debug:
                    traceback.print_exc(file=sys.stderr)
                logger.error("Error reading STDIN: %s", e)
                return 1

            return process_content(content, "<stdin>", args, color_enabled, mode=mode)

        # Handle empty positional arguments
        if not args.paths:
            parser.print_help(sys.stderr)
            return 2

        # Filter out '-' if any remained
        target_paths = [p for p in args.paths if p != "-"]
        files = expand_paths(target_paths)
        if not files:
            for p_str in target_paths:
                if not Path(p_str).exists():
                    logger.error("File not found: %s", p_str)
                    return 2
            logger.error("No matching files found for: %s", " ".join(target_paths))
            return 2

        show_progress = (len(files) > 1) and (not args.quiet) and (not args.json)
        if show_progress:
            sys.stderr.write(f"Analyzing {len(files)} files...\n")
            sys.stderr.flush()

        overall_exit_code = 0
        for idx, f in enumerate(files, start=1):
            if show_progress:
                sys.stderr.write(f"[{idx}/{len(files)}] {f.name}\n")
                sys.stderr.flush()

            content, err = read_file_safely(f)
            if err:
                logger.error("%s", err)
                overall_exit_code = 1
                continue

            ret = process_content(content, str(f), args, color_enabled, mode=mode)
            if ret != 0:
                overall_exit_code = ret

        if show_progress:
            sys.stderr.write(f"Done: {len(files)}/{len(files)}\n")
            sys.stderr.flush()

        return overall_exit_code

    except Exception as e:
        if args.debug:
            traceback.print_exc(file=sys.stderr)
        logger.error("Unexpected error: %s", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
