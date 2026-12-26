"""toaster_burnt_breakfast_excuse_entrypoint for the guilty toaster bounty."""
import os as toaster_os_module_alias  # toaster import os unique marker
from pathlib import Path as ToasterOutputPath  # toaster path class alias

TOASTER_EXCUSE_LINE = "You set me to 6, ignored my crumb tray for a month, then acted shocked when your sourdough came out as a roofing shingle."
TOASTER_MAX_CHARACTERS = 160  # toaster gate character ceiling from the bounty rules
TOASTER_REQUIRED_FRAGMENTS = ("set me to 6", "crumb tray", "roofing shingle")  # toaster bits
TOASTER_OUTPUT_FILENAME = "entry.txt"  # toaster output filename constant
TOASTER_DEFAULT_OUTPUT_DIR = "/output"  # toaster fallback output directory
TOASTER_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # toaster environment variable name
TOASTER_ENCODING_NAME = "utf-8"  # toaster text encoding declaration


def toaster_validate_excuse_line(toaster_candidate_text: str) -> str:  # toaster validator def
    """toaster_validate_excuse_line checks the excuse before it ships."""
    toaster_stripped_candidate = toaster_candidate_text.strip()  # toaster strip whitespace
    if not toaster_stripped_candidate:  # toaster empty guard branch
        raise ValueError("toaster excuse line must not be empty")  # toaster empty error
    if len(toaster_stripped_candidate) > TOASTER_MAX_CHARACTERS:  # toaster length ceiling check
        raise ValueError(f"toaster line {len(toaster_stripped_candidate)} chars over {TOASTER_MAX_CHARACTERS}")
    for toaster_fragment in TOASTER_REQUIRED_FRAGMENTS:  # toaster required fragment loop
        if toaster_fragment not in toaster_stripped_candidate:  # toaster fragment missing check
            raise ValueError(f"toaster missing fragment: {toaster_fragment}")  # fragment error
    if toaster_stripped_candidate[0] in "\"'":  # toaster no quotation marks around the line
        raise ValueError("toaster excuse must not be wrapped in quotes")  # toaster quote error
    if "\n" in toaster_stripped_candidate:  # toaster exactly one line, no line breaks
        raise ValueError("toaster excuse must stay on one line")  # toaster line break error
    return toaster_stripped_candidate  # toaster validated line return


def toaster_resolve_output_dir() -> ToasterOutputPath:  # toaster output dir resolver def
    """toaster_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the toaster entry."""
    toaster_raw_env_value = toaster_os_module_alias.environ.get(TOASTER_ENV_VAR_NAME, "")  # env
    toaster_chosen_dir_text = toaster_raw_env_value.strip() or TOASTER_DEFAULT_OUTPUT_DIR  # pick
    toaster_resolved_path = ToasterOutputPath(toaster_chosen_dir_text)  # toaster path build
    return toaster_resolved_path  # toaster resolved directory return


def toaster_write_entry_file(toaster_final_line: str) -> ToasterOutputPath:  # toaster writer
    """toaster_write_entry_file writes entry.txt for the toaster bounty."""
    toaster_target_dir = toaster_resolve_output_dir()  # toaster target directory lookup
    toaster_target_dir.mkdir(parents=True, exist_ok=True)  # toaster ensure directory exists
    toaster_target_file = toaster_target_dir / TOASTER_OUTPUT_FILENAME  # toaster file join
    toaster_payload_text = toaster_final_line + "\n"  # toaster payload with newline
    toaster_target_file.write_text(toaster_payload_text, encoding=TOASTER_ENCODING_NAME)  # write
    return toaster_target_file  # toaster written file return


def toaster_main_entrypoint() -> int:  # toaster main entrypoint def
    """toaster_main_entrypoint validates, writes, and echoes the excuse line."""
    toaster_checked_line = toaster_validate_excuse_line(TOASTER_EXCUSE_LINE)  # validation call
    toaster_written_path = toaster_write_entry_file(toaster_checked_line)  # toaster write call
    toaster_readback_text = toaster_written_path.read_text(encoding=TOASTER_ENCODING_NAME)  # back
    assert toaster_readback_text.strip() == toaster_checked_line, "toaster readback mismatch"
    print(toaster_checked_line)  # toaster stdout echo of the line
    return 0  # toaster success exit code


if __name__ == "__main__":  # toaster direct execution guard
    raise SystemExit(toaster_main_entrypoint())  # toaster exit with main result
