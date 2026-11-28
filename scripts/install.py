"""Install only the kit's named directory symlinks into a confirmed Codex root."""
import argparse
import os
from pathlib import Path

NAMES = ("framework-next-cut", "framework-evolve", "framework-closeout", "framework-architecture-review", "framework-improvement", "immersive-ecosystem", "immersive-framework-install", "immersive-framework-player")


def configure(source, root, *, check=False):
    source = source.resolve(strict=True)
    root = root.resolve()
    if root.is_relative_to(source) or source.is_relative_to(root):
        raise ValueError("Source and discovery root must be separate")

    pending = []
    for name in NAMES:
        target = source / name
        link = root / name
        if not (target / "SKILL.md").is_file():
            raise FileNotFoundError(target / "SKILL.md")
        if link.is_symlink() and link.resolve() == target:
            continue
        if os.path.lexists(link):
            raise FileExistsError(f"Skill destination already occupied: {link}")
        pending.append((link, target))

    if not check and pending:
        root.mkdir(parents=True, exist_ok=True)
        created = []
        try:
            for link, target in pending:
                os.symlink(target, link, target_is_directory=True)
                created.append((link, target))
        except OSError as error:
            rollback_errors = []
            for link, target in reversed(created):
                try:
                    if link.is_symlink() and link.resolve() == target:
                        link.unlink()
                except OSError as rollback_error:
                    rollback_errors.append(str(rollback_error))
            if rollback_errors:
                raise OSError("Rollback incomplete: " + "; ".join(rollback_errors)) from error
            raise

    return tuple(link.name for link, _ in pending)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Confirmed Codex discovery root")
    parser.add_argument("--check", action="store_true", help="Preflight without writes")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "skills"
    try:
        changed = configure(source, args.root, check=args.check)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    for name in NAMES:
        state = ("pending" if args.check else "created") if name in changed else "existing"
        print(f"{state}: {args.root.resolve() / name} -> {source / name}")


if __name__ == "__main__":
    main()
