import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import install


class InstallationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "discovery"
        self.source = Path(temp.name) / "skills"
        for name in install.NAMES:
            directory = self.source / name
            directory.mkdir(parents=True)
            (directory / "SKILL.md").write_text(name, encoding="utf-8")

    def require_native_symlinks(self):
        probe = self.source.parent / "probe"
        try:
            probe.symlink_to(self.source, target_is_directory=True)
        except OSError as error:
            if getattr(error, "winerror", None) == 1314:
                self.skipTest("Windows denied directory symlinks (WinError 1314)")
            raise
        probe.unlink()

    def test_native_clean_install_and_repeat(self):
        self.require_native_symlinks()
        self.assertEqual(install.configure(self.source, self.root), install.NAMES)
        self.assertEqual(install.configure(self.source, self.root), ())
        for name in install.NAMES:
            link = self.root / name
            self.assertTrue(link.is_symlink())
            self.assertEqual(link.resolve(), self.source / name)

    def test_last_destination_collision_is_read_only(self):
        self.root.mkdir()
        collision = self.root / install.NAMES[-1]
        collision.mkdir()
        with self.assertRaises(FileExistsError):
            install.configure(self.source, self.root)
        self.assertEqual(list(self.root.iterdir()), [collision])

    def test_check_does_not_create_root(self):
        self.assertEqual(install.configure(self.source, self.root, check=True), install.NAMES)
        self.assertFalse(self.root.exists())

    def test_native_rollback_preserves_existing_correct_link(self):
        self.require_native_symlinks()
        self.root.mkdir()
        first, *remaining = install.NAMES
        last = remaining[-1]
        (self.root / first).symlink_to(self.source / first, target_is_directory=True)
        real_symlink = os.symlink

        def fail_on_last(src, dst, **kwargs):
            if dst.name == last:
                raise OSError("injected failure")
            real_symlink(src, dst, **kwargs)

        with patch.object(install.os, "symlink", side_effect=fail_on_last):
            with self.assertRaises(OSError):
                install.configure(self.source, self.root)
        self.assertEqual(list(self.root.iterdir()), [self.root / first])
        self.assertEqual((self.root / first).resolve(), self.source / first)

    def test_foreign_and_dangling_links_are_collisions(self):
        self.require_native_symlinks()
        self.root.mkdir()
        link = self.root / install.NAMES[-1]
        link.symlink_to(self.source / "missing", target_is_directory=True)
        with self.assertRaises(FileExistsError):
            install.configure(self.source, self.root)
        self.assertEqual(list(self.root.iterdir()), [link])


    def test_batch_and_rollback_with_simulated_link_api(self):
        first, *remaining = install.NAMES
        last = remaining[-1]
        links = {self.root / first: self.source / first}
        real_resolve = Path.resolve

        def create(target, link, *, target_is_directory):
            self.assertTrue(target_is_directory)
            links[link] = target

        def fail_on_last(target, link, **kwargs):
            if link.name == last:
                raise OSError("injected failure")
            create(target, link, **kwargs)

        def resolve(path, *args, **kwargs):
            return links[path] if path in links else real_resolve(path, *args, **kwargs)

        with (
            patch.object(Path, "is_symlink", lambda path: path in links),
            patch.object(Path, "resolve", resolve),
            patch.object(Path, "unlink", lambda path: links.pop(path)),
            patch.object(install.os, "symlink", side_effect=fail_on_last) as symlink,
        ):
            with self.assertRaisesRegex(OSError, "injected failure"):
                install.configure(self.source, self.root)
            self.assertEqual(links, {self.root / first: self.source / first})
            symlink.side_effect = create
            self.assertEqual(install.configure(self.source, self.root), tuple(remaining))
            self.assertEqual(install.configure(self.source, self.root), ())
            self.assertEqual(symlink.call_count, 2 * len(remaining))
