import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('package', Path(__file__).resolve().parents[1] / 'scripts/package.py')
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / 'checkout'
        registry = package.load(package.ROOT, '.devnorm-files.json')
        for name in [r['path'] for r in registry['files']] + ['.devnorm-files.json']:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(package.ROOT / name, p)

    def tearDown(self):
        self.temp.cleanup()

    def test_delivery_and_exact_release_round_trip(self):
        artifact, release, skills = package.verify(self.root)
        result = package.restore_release(self.root, self.base / 'release')
        restored = Path(result['source'])
        self.assertEqual(package.load(restored, 'artifact.json'), release)
        self.assertEqual(package.identity(release), artifact['artifactHash'])
        self.assertEqual(len(skills), 9)
        for row in release['files']:
            self.assertEqual(package.file_entry(restored, row['path']), row)

    def test_resealed_legacy_marketplace_name_fails_for_current_release(self):
        name = '.claude-plugin/marketplace.json'
        marketplace = package.load(self.root, name)
        self.assertEqual(marketplace['name'], 'devnorm')
        marketplace['name'] = 'devnorm-local'
        (self.root / name).write_bytes(package.canonical(marketplace))

        release = package.load(self.root, 'release-artifact.json')
        marketplace['plugins'][0]['source'] = './plugin'
        original = next(row for row in release['files'] if row['path'] == name)
        original['hash'] = package.sha(package.canonical(marketplace))
        (self.root / 'release-artifact.json').write_bytes(package.canonical(release))

        artifact = package.load(self.root, 'artifact.json')
        artifact['artifactHash'] = package.identity(release)
        payload = package.entries(artifact['files'])
        for path in (name, 'release-artifact.json'):
            payload[path] = package.file_entry(self.root, path)
        artifact['files'] = [row for _, row in sorted(payload.items())]
        (self.root / 'artifact.json').write_bytes(package.canonical(artifact))
        registered = {**payload, 'artifact.json': package.file_entry(self.root, 'artifact.json')}
        (self.root / 'SHA256SUMS').write_text(''.join(
            f"{row['hash']}  {path}\n" for path, row in sorted(registered.items())))
        registered['SHA256SUMS'] = package.file_entry(self.root, 'SHA256SUMS')
        (self.root / '.devnorm-files.json').write_bytes(package.canonical({
            'schemaVersion': 1, 'artifactHash': artifact['artifactHash'],
            'files': [row for _, row in sorted(registered.items())]}))

        with self.assertRaisesRegex(ValueError, 'marketplace identity mismatch'):
            package.verify(self.root)

    def test_corrupt_resource_fails(self):
        (self.root / 'skills/devnorm/SKILL.md').write_text('changed')
        with self.assertRaisesRegex(ValueError, 'bytes or mode'):
            package.verify(self.root)

    def test_executable_bit_change_fails(self):
        p = self.root / 'skills/devnorm/SKILL.md'
        p.chmod(0o755)
        with self.assertRaisesRegex(ValueError, 'bytes or mode'):
            package.verify(self.root)

    def test_extra_runtime_file_fails(self):
        (self.root / 'skills/devnorm/unknown.txt').write_text('extra')
        with self.assertRaisesRegex(ValueError, 'unregistered runtime'):
            package.verify(self.root)

    def test_repository_maintenance_files_are_preserved(self):
        p = self.root / 'CONTRIBUTING.md'
        p.write_text('repository documentation')
        package.verify(self.root)
        self.assertEqual(p.read_text(), 'repository documentation')

    def test_repository_documents_can_change_without_changing_the_release(self):
        before = package.load(self.root, 'release-artifact.json')
        for name in package.REPOSITORY_DOCUMENTS:
            (self.root / name).write_text('Repository-maintained instructions\n')
        package.verify(self.root)
        result = package.restore_release(self.root, self.base / 'from-edited-docs')
        self.assertEqual(package.load(Path(result['source']), 'artifact.json'), before)

    def test_archived_document_changes_and_extra_files_fail(self):
        archive = self.root / 'docs/generated'
        extra = archive / 'unknown.txt'
        extra.write_text('unaccepted')
        with self.assertRaisesRegex(ValueError, 'unregistered runtime'):
            package.verify(self.root)
        extra.unlink()
        (archive / 'README.md').write_text('changed accepted original')
        with self.assertRaisesRegex(ValueError, 'bytes or mode'):
            package.verify(self.root)

    def test_readme_link_projection_requires_the_accepted_original(self):
        mapped = 'docs/generated/README.md'
        original = (b'# Navigation\n<!-- devnorm:kit-readme-links -->\n'
                    b'[entry](skills/devnorm/SKILL.md#example)\n'
                    b'[guide]: <skills/devnorm/INSTALL.md> "Guide"\n'
                    b'[home](#navigation) [external](https://example.com/skills/)\n')
        expected = package.sha(original)
        view = original.replace(b'(skills/', b'(../../skills/').replace(b'<skills/', b'<../../skills/')
        file = self.root / mapped
        file.write_bytes(view)
        self.assertEqual(package.original_readme(self.root, mapped, expected), original)
        for invalid in (original, view.replace(b'# Navigation', b'# Other'),
                        view.replace(b'(../../skills/', b'(skills/')):
            file.write_bytes(invalid)
            with self.assertRaises(ValueError):
                package.original_readme(self.root, mapped, expected)
        older = b'[entry](skills/devnorm/SKILL.md)\n'
        file.write_bytes(older)
        self.assertEqual(package.original_readme(self.root, mapped, package.sha(older)), older)

    def test_legacy_document_layout_still_reconstructs_the_same_release(self):
        artifact = package.load(self.root, 'artifact.json')
        payload = package.entries(artifact['files'])
        for name in package.REPOSITORY_DOCUMENTS:
            old = 'docs/generated/' + name
            row = payload.pop(old)
            shutil.move(self.root / old, self.root / name)
            payload[name] = {**row, 'path': name}
        artifact['files'] = [row for _, row in sorted(payload.items())]
        (self.root / 'artifact.json').write_bytes(package.canonical(artifact))
        registered = {**payload, 'artifact.json': package.file_entry(self.root, 'artifact.json')}
        (self.root / 'SHA256SUMS').write_text(''.join(
            f"{row['hash']}  {name}\n" for name, row in sorted(registered.items())))
        registered['SHA256SUMS'] = package.file_entry(self.root, 'SHA256SUMS')
        (self.root / '.devnorm-files.json').write_bytes(package.canonical({
            'schemaVersion': 1, 'artifactHash': artifact['artifactHash'],
            'files': [row for _, row in sorted(registered.items())]}))
        package.verify(self.root)
        result = package.restore_release(self.root, self.base / 'legacy')
        self.assertEqual(package.load(Path(result['source']), 'artifact.json'),
                         package.load(self.root, 'release-artifact.json'))

    def test_symlink_resource_fails(self):
        p = self.root / 'skills/devnorm/SKILL.md'
        p.unlink()
        p.symlink_to(package.ROOT / 'skills/devnorm/SKILL.md')
        with self.assertRaisesRegex(ValueError, 'symlink'):
            package.verify(self.root)

    def test_restore_never_overwrites_destination(self):
        destination = self.base / 'existing'
        destination.mkdir()
        (destination / 'user.txt').write_text('preserve')
        with self.assertRaisesRegex(ValueError, 'already exists'):
            package.restore_release(self.root, destination)
        self.assertEqual((destination / 'user.txt').read_text(), 'preserve')


class GuideTests(unittest.TestCase):
    def test_current_guides_follow_artifact_including_all_install_commands(self):
        release = package.load(package.ROOT, 'release-artifact.json')
        artifact = package.load(package.ROOT, 'artifact.json')
        version = release['version']
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs').mkdir()
            names = ('README.md', 'INSTALL.md', 'docs/DELIVERY.md')
            original = {name: (package.ROOT / name).read_text() for name in names}
            for name, text in original.items():
                (root / name).write_text(text)
            package.verify_guides(root, artifact, release)
            for name, needle, replacement in [
                ('README.md', 'tagged%20release-v' + version, 'tagged%20release-v0.0.0'),
                ('README.md', 'tree/v' + version, 'tree/v0.0.0'),
                ('README.md', 'checkout: `' + version + '`', 'checkout: `0.0.0`'),
                ('INSTALL.md', 'devnorm-kit@v' + version, 'devnorm-kit@v0.0.0'),
                ('INSTALL.md', 'devnorm-kit#v' + version, 'devnorm-kit#v0.0.0'),
                ('INSTALL.md', 'at version `' + version + '`', 'at version `0.0.0`'),
                ('docs/DELIVERY.md', '## Public delivery ' + version, '## Public delivery 0.0.0'),
                ('docs/DELIVERY.md', release['candidateHash'], 'a' * 64),
                ('docs/DELIVERY.md', release['recordHash'], 'b' * 64),
                ('docs/DELIVERY.md', artifact['artifactHash'], 'c' * 64),
            ]:
                with self.subTest(name=name, field=needle):
                    self.assertIn(needle, original[name])
                    (root / name).write_text(original[name].replace(needle, replacement, 1))
                    with self.assertRaises(ValueError):
                        package.verify_guides(root, artifact, release)
                    (root / name).write_text(original[name])
            with (root / 'docs/DELIVERY.md').open('a') as doc:
                doc.write('\n## Public delivery historical\nOld acceptance and artifact.\n')
            package.verify_guides(root, artifact, release)


class PathTests(unittest.TestCase):
    def test_unsafe_and_duplicate_paths_fail(self):
        row = {'path': '../outside', 'mode': '0644', 'hash': 'a' * 64}
        with self.assertRaisesRegex(ValueError, 'unsafe'):
            package.entries([row])
        row['path'] = 'same'
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            package.entries([row, row])


if __name__ == '__main__':
    unittest.main()
