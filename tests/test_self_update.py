import hashlib
import io
import json
import unittest
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

import ducky.self_update as self_update
from ducky.self_update import (
    _version_tuple,
    auto_update_background,
    check_for_update,
    download_and_install,
    force_check_update,
    queue_pending_update,
    rollback_update,
)


def student_manifest(version="99.0.0", build_id="release-123", digest="a" * 64):
    return {
        "build_type": "student",
        "version": version,
        "build_id": build_id,
        "download_url": f"{self_update.R2_BASE_URL}/releases/v{version}-{build_id}/ducky_student-v{version}.zip",
        "sha256": digest,
        "release_notes": "fixture",
    }


def manifest_response(manifest, url=self_update.R2_LATEST_JSON):
    response = MagicMock()
    response.read.return_value = json.dumps(manifest).encode()
    response.geturl.return_value = url
    response.headers = {}
    response.__enter__.return_value = response
    return response


class SelfUpdateTests(unittest.TestCase):
    def test_queue_pending_update_writes_a_replaceable_marker(self):
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as temp_dir:
            self._assert_pending_update_marker(Path(temp_dir))

    @staticmethod
    def _assert_pending_update_marker(tmp_path):
        marker = tmp_path / ".ducky-update-pending.json"
        result = {
            "update_available": True,
            "download_url": student_manifest()["download_url"],
            "sha256": "a" * 64,
            "latest_version": "99.0.0",
            "latest_build_id": "release-123",
        }
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch("ducky.self_update._get_marker_path", return_value=marker),
        ):
            assert queue_pending_update(result)
        saved = json.loads(marker.read_text(encoding="utf-8"))
        assert saved["download_url"] == result["download_url"]
        assert saved["sha256"] == result["sha256"]
        assert saved["build_id"] == result["latest_build_id"]

    def test_auto_update_background_reports_live_result(self):
        seen = []
        with (
            patch("ducky.config.load_config", return_value={"auto_update_app": True}),
            patch.object(self_update, "__build_type__", "student"),
            patch("ducky.self_update.check_for_update", return_value={
                "update_available": False,
                "current_version": "0.5.1",
                "latest_version": "0.5.1",
                "download_url": "",
                "error": None,
            }),
            patch("ducky.self_update._get_lock_path") as lock_path,
        ):
            lock_path.return_value.exists.return_value = False
            auto_update_background(on_result=seen.append)
        self.assertEqual(seen[0]["latest_version"], "0.5.1")
    def test_check_for_update_returns_expected_keys(self):
        result = check_for_update()
        self.assertIn("update_available", result)
        self.assertIn("current_version", result)
        self.assertIn("latest_version", result)
        self.assertIn("download_url", result)
        self.assertIn("release_notes", result)
        self.assertIn("sha256", result)
        self.assertIn("error", result)

    def test_check_for_update_handles_network_error(self):
        with patch.object(self_update, "__build_type__", "student"), patch("ducky.self_update._open_student_url", side_effect=Exception("network error")):
            result = check_for_update()
            self.assertIsNotNone(result.get("error"))
            self.assertFalse(result["update_available"])

    def test_check_for_update_handles_timeout(self):
        with patch.object(self_update, "__build_type__", "student"), patch("ducky.self_update._open_student_url", side_effect=TimeoutError("timed out")):
            result = check_for_update()
            self.assertIsNotNone(result.get("error"))

    def test_version_tuple_basic(self):
        self.assertEqual(_version_tuple("0.4.0"), (0, 4, 0))

    def test_version_tuple_with_v_prefix(self):
        self.assertEqual(_version_tuple("v1.2.3"), (1, 2, 3))

    def test_version_tuple_with_partial(self):
        self.assertEqual(_version_tuple("1.2.3"), (1, 2, 3))

    def test_check_for_update_compares_versions(self):
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "_open_student_url", return_value=manifest_response(student_manifest())),
        ):
            result = check_for_update()
        self.assertTrue(result["update_available"])
        self.assertEqual(result["latest_version"], "99.0.0")

    def test_check_for_update_same_version_same_build(self):
        from ducky import __build_id__, __version__

        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "_open_student_url", return_value=manifest_response(student_manifest(__version__, __build_id__))),
        ):
            result = check_for_update()
        self.assertFalse(result["update_available"])

    def test_download_and_install_missing_checksum_rejected_without_network(self):
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "_open_student_url") as request,
        ):
            result = download_and_install(student_manifest()["download_url"], "", expected_version="99.0.0", expected_build_id="release-123")
        self.assertFalse(result["ok"])
        request.assert_not_called()

    def test_rollback_update_no_backup(self):
        with patch("ducky.self_update.Path") as MockPath:
            mock_backup = MagicMock()
            mock_backup.exists.return_value = False
            MockPath.return_value.parent.parent.__truediv__ = MagicMock(return_value=mock_backup)
            result = rollback_update()
            self.assertFalse(result["ok"])

    def test_module_has_expected_functions(self):
        import ducky.self_update as m

        self.assertTrue(callable(m.check_for_update))
        self.assertTrue(callable(m.download_and_install))
        self.assertTrue(callable(m.rollback_update))
        self.assertTrue(callable(m._version_tuple))


class StudentReleaseChannelTests(unittest.TestCase):
    def test_startup_student_update_applies_cloudflare_release_before_ui(self):
        with TemporaryDirectory() as temp_dir:
            lock_path = Path(temp_dir) / ".ducky-update.lock"
            checked = {
                "update_available": True,
                "latest_version": "0.5.2",
                "latest_build_id": "new-build",
                "download_url": "https://pub.example/releases/student.zip",
                "sha256": "a" * 64,
                "error": None,
            }
            installed = {"ok": True, "version": "0.5.2s", "message": "updated"}
            with (
                patch("ducky.config.load_config", return_value={"auto_update_app": True}),
                patch.object(self_update, "apply_pending_update", return_value=None),
                patch.object(self_update, "check_for_update", return_value=checked) as check,
                patch.object(self_update, "download_and_install", return_value=installed) as install,
                patch.object(self_update, "_get_lock_path", return_value=lock_path),
                patch.object(self_update, "queue_pending_update") as queue,
            ):
                result = self_update.startup_student_update()

            check.assert_called_once_with()
            install.assert_called_once_with(checked["download_url"], checked["sha256"], expected_version=checked["latest_version"], expected_build_id=checked["latest_build_id"])
            queue.assert_not_called()
            self.assertTrue(result["updated"])
            self.assertTrue(result["restart_required"])

    def test_startup_student_update_is_offline_safe(self):
        with patch("ducky.config.load_config", return_value={"auto_update_app": True}), patch.object(
            self_update, "apply_pending_update", return_value=None
        ), patch.object(
            self_update, "check_for_update", return_value={"error": "offline", "update_available": False}
        ):
            result = self_update.startup_student_update()

        self.assertFalse(result["updated"])
        self.assertEqual(result["check"]["error"], "offline")

    def test_student_build_uses_r2_manifest_not_github(self):
        r2 = student_manifest()
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "_check_r2_latest", return_value=r2),
            patch.object(self_update, "force_check_update") as github_check,
        ):
            result = self_update.check_for_update()

        github_check.assert_not_called()
        self.assertTrue(result["update_available"])
        self.assertEqual(result["latest_version"], "99.0.0")
        self.assertEqual(result["download_url"], r2["download_url"])

    def test_student_build_detects_same_version_cloudflare_rebuild(self):
        """A changed R2 artifact must not be hidden by an unchanged version."""
        r2 = student_manifest("0.5.1", "new-student-build")
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "__version__", "0.5.1"),
            patch.object(self_update, "__build_id__", "old-student-build"),
            patch.object(self_update, "_check_r2_latest", return_value=r2),
        ):
            result = self_update.check_for_update()

        self.assertTrue(result["update_available"])
        self.assertEqual(result["latest_version"], "0.5.1")
        self.assertEqual(result["latest_build_id"], "new-student-build")

    def test_legacy_student_updater_uses_compatible_build_id(self):
        """Missing __build_id__ must not prevent an old install upgrading."""
        r2 = student_manifest("0.5.2", "new-student-build")
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "__version__", "0.5.1s"),
            patch.object(self_update, "__build_id__", "legacy"),
            patch.object(self_update, "_check_r2_latest", return_value=r2),
        ):
            result = self_update.check_for_update()

        self.assertTrue(result["update_available"])
        self.assertEqual(result["latest_version"], "0.5.2")

    def test_student_build_never_offers_downgrade_on_older_manifest(self):
        """Regression: a stale/rolled-back latest.json with an OLDER version
        but a different build fingerprint must NOT be offered as an update.

        The old logic let ``build_newer`` (different build_id) alone trigger an
        update regardless of version, so students could be downgraded from, say,
        0.5.2 to a re-served 0.5.1 build. ``build_newer`` must only apply when
        the version is the same or newer than the installed one."""
        r2 = student_manifest("0.5.1", "stale-older-build")
        with (
            patch.object(self_update, "__build_type__", "student"),
            patch.object(self_update, "__version__", "0.5.2"),
            patch.object(self_update, "__build_id__", "current-build-0.5.2"),
            patch.object(self_update, "_check_r2_latest", return_value=r2),
        ):
            result = self_update.check_for_update()

        self.assertFalse(
            result["update_available"],
            "older version with a different build id must not be offered",
        )
        self.assertEqual(result["latest_version"], "0.5.1")


class ForceCheckUpdateTests(unittest.TestCase):
    """Tests for :func:`ducky.self_update.force_check_update`."""

    def test_force_check_returns_proof_fields(self):
        """force_check_update should include proof fields on success."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"tag_name": "v99.99.99", "assets": [], "body": "test"}'
        mock_response.__enter__ = lambda s: s
        mock_response.__exit__ = MagicMock(return_value=False)

        with patch("ducky.self_update.urllib.request.urlopen", return_value=mock_response):
            result = force_check_update(github_owner="test", github_repo="test")

        self.assertEqual(result.get("source"), "force-live-github")
        self.assertFalse(result.get("used_cache", True))
        self.assertEqual(result.get("version_source"), "live-checked")
        self.assertIn("checked_at", result)
        self.assertEqual(result.get("latest_version"), "99.99.99")

    def test_force_check_error_returns_proof_fields(self):
        """force_check_update should include proof fields even on error."""
        with patch("ducky.self_update.urllib.request.urlopen", side_effect=Exception("network error")):
            result = force_check_update(github_owner="test", github_repo="test")

        self.assertEqual(result.get("source"), "error")
        self.assertFalse(result.get("used_cache", True))
        self.assertEqual(result.get("version_source"), "error")
        self.assertIsNotNone(result.get("error"))
        self.assertIn("checked_at", result)

    def test_force_check_never_uses_cache(self):
        """used_cache should always be False, never fallback."""
        with patch("ducky.self_update.urllib.request.urlopen", side_effect=Exception("fail")):
            result = force_check_update(github_owner="x", github_repo="y")

        self.assertFalse(result["used_cache"])
        self.assertEqual(result["source"], "error")

    def test_force_check_no_repo_returns_error(self):
        """Without owner/repo (and no configured default), force_check_update
        should fail gracefully rather than hitting the live GitHub API."""
        with patch("ducky.self_update._get_github_repo", return_value=("", "")):
            result = force_check_update(github_owner="", github_repo="")
        self.assertEqual(result["source"], "error")
        self.assertIsNotNone(result["error"])

    def test_force_check_sentinel_version(self):
        """force_check_update should return the exact sentinel version from GitHub."""
        sentinel = "v99.99.99-test-live"
        mock_response = MagicMock()
        mock_response.read.return_value = (
            b'{"tag_name": "' + sentinel.encode() + b'", "assets": [], "body": "Integration test"}'
        )
        mock_response.__enter__ = lambda s: s
        mock_response.__exit__ = MagicMock(return_value=False)

        with patch("ducky.self_update.urllib.request.urlopen", return_value=mock_response):
            result = force_check_update(github_owner="test", github_repo="test")

        self.assertEqual(result["latest_version"], "99.99.99-test-live")
        self.assertEqual(result["source"], "force-live-github")
        self.assertFalse(result["used_cache"])
        self.assertEqual(result["version_source"], "live-checked")

    def test_check_for_update_force_true_dispatches_to_force_check(self):
        """check_for_update(force=True) should route to force_check_update."""
        with patch("ducky.self_update.force_check_update") as mock_force:
            mock_force.return_value = {"source": "force-live-github", "used_cache": False, "latest_version": "99.99.99"}
            from ducky.self_update import check_for_update
            result = check_for_update(force=True)
            mock_force.assert_called_once()
            # The mock return value should be returned (or merged into default)
            if "source" in result:
                self.assertEqual(result["source"], "force-live-github")

    def test_github_api_override_config(self):
        """force_check_update should use github_api_override_base when configured."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"tag_name": "v99.0.0", "assets": [], "body": ""}'
        mock_response.__enter__ = lambda s: s
        mock_response.__exit__ = MagicMock(return_value=False)

        with (
            patch("ducky.self_update.urllib.request.urlopen", return_value=mock_response) as mock_urlopen,
            patch("ducky.config.load_config", return_value={
                "github_api_override_base": "http://127.0.0.1:9999",
            }),
        ):
            result = force_check_update(github_owner="test", github_repo="test")

            # Verify it used the override base URL
            call_url = mock_urlopen.call_args[0][0].full_url
            self.assertIn("127.0.0.1:9999", call_url)
            self.assertNotIn("api.github.com", call_url)

            self.assertTrue(result["latest_version"], "99.0.0")


class DownloadSourceContractTests(unittest.TestCase):
    def test_full_build_never_offers_student_zip(self):
        """A newer GitHub tag must not replace a teacher build with a student ZIP."""
        with (
            patch.object(self_update, "__build_type__", "full"),
            patch.object(self_update, "_open_student_url") as request,
            patch.object(self_update, "_check_r2_latest") as manifest,
        ):
            result = check_for_update()
        self.assertFalse(result["update_available"])
        self.assertEqual(result["download_url"], "")
        self.assertIn("full edition", result["notice"])
        request.assert_not_called()
        manifest.assert_not_called()

    def test_force_live_is_information_only(self):
        response = manifest_response({"tag_name": "v99.0.0", "zipball_url": "https://example.com/source.zip"})
        with patch.object(self_update.urllib.request, "urlopen", return_value=response):
            result = force_check_update(github_owner="test", github_repo="test")
        self.assertEqual(result["latest_version"], "99.0.0")
        self.assertFalse(result["update_available"])
        self.assertEqual(result["download_url"], "")
        self.assertIn("version check only", result["notice"])

    def test_full_build_discards_legacy_pending_student_offer(self):
        with TemporaryDirectory() as tmp:
            marker = Path(tmp) / "marker.json"
            marker.write_text(json.dumps({"download_url": student_manifest()["download_url"], "sha256": "a" * 64}))
            with (
                patch.object(self_update, "__build_type__", "full"),
                patch("ducky.config.load_config", return_value={"auto_update_app": True}),
                patch.object(self_update, "_get_marker_path", return_value=marker),
                patch.object(self_update, "_open_student_url") as request,
            ):
                self.assertIsNone(self_update.apply_pending_update())
            self.assertFalse(marker.exists())
            request.assert_not_called()

    def test_student_manifest_rejects_wrong_channel_missing_hash_and_wrong_path(self):
        valid = student_manifest()
        variants = [
            {**valid, "build_type": "full"},
            {**valid, "sha256": ""},
            {**valid, "build_id": ""},
            {**valid, "version": "9" * 5000 + ".0.0"},
            {**valid, "download_url": valid["download_url"].replace("v99.0.0.zip", "v98.0.0.zip")},
        ]
        for manifest in variants:
            with self.subTest(manifest=manifest):
                with patch.object(self_update, "_open_student_url", return_value=manifest_response(manifest)):
                    self.assertIsNone(self_update._check_r2_latest())
        with patch.object(self_update, "_open_student_url", return_value=manifest_response(valid, "https://example.com/latest.json")):
            self.assertIsNone(self_update._check_r2_latest())
        with patch.object(self_update, "_open_student_url", return_value=manifest_response(valid)):
            self.assertEqual(self_update._check_r2_latest()["build_id"], "release-123")

    def test_pending_student_offer_without_build_id_is_discarded(self):
        with TemporaryDirectory() as tmp:
            marker = Path(tmp) / "marker.json"
            marker.write_text(json.dumps({
                "download_url": student_manifest()["download_url"], "sha256": "a" * 64,
                "version": "99.0.0", "checked_at": datetime.now(timezone.utc).isoformat(),
            }))
            with (
                patch.object(self_update, "__build_type__", "student"),
                patch("ducky.config.load_config", return_value={"auto_update_app": True}),
                patch.object(self_update, "_get_marker_path", return_value=marker),
                patch.object(self_update, "_open_student_url") as request,
            ):
                self.assertIsNone(self_update.apply_pending_update())
            self.assertFalse(marker.exists())
            request.assert_not_called()

    @staticmethod
    def archive(version="99.0.0s", edition="student", build_id="release-123"):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as archive:
            archive.writestr("src/ducky/__init__.py", f"__version__ = {version!r}\n__build_type__ = {edition!r}\n__build_id__ = {build_id!r}\n")
            archive.writestr("src/ducky/updated.py", "# fixture")
        return buf.getvalue()

    def install_fixture(self, data, *, edition="student", manifest_version="99.0.0", digest=None, expect_ok=False):
        manifest = student_manifest(manifest_version, digest=digest or hashlib.sha256(data).hexdigest())
        with TemporaryDirectory() as tmp:
            pkg = Path(tmp) / "ducky"
            pkg.mkdir()
            (pkg / "original.py").write_text("# fixture")
            response = MagicMock()
            response.read.side_effect = [data, b""]
            response.headers = {}
            response.geturl.return_value = manifest["download_url"]
            response.__enter__.return_value = response
            with (
                patch.object(self_update, "__file__", str(pkg / "self_update.py")),
                patch.object(self_update, "__build_type__", edition),
                patch.object(self_update, "__version__", "0.5.2s"),
                patch.object(self_update, "_open_student_url", return_value=response) as request,
            ):
                result = download_and_install(
                    manifest["download_url"], manifest["sha256"],
                    expected_version=manifest["version"], expected_build_id=manifest["build_id"],
                )
            self.assertEqual(result["ok"], expect_ok, result)
            if expect_ok:
                self.assertTrue((pkg / "updated.py").is_file())
                self.assertTrue((pkg.parent / "ducky.bak" / "original.py").is_file())
            else:
                self.assertEqual((pkg / "original.py").read_text(), "# fixture")
                self.assertFalse((pkg / "updated.py").exists())
                self.assertFalse((pkg.parent / "ducky.bak").exists())
            if edition == "full" or manifest_version == "0.5.1":
                request.assert_not_called()
            return result

    def test_full_build_cannot_install_even_a_checksummed_student_archive(self):
        self.install_fixture(self.archive(), edition="full")

    def test_student_install_rejects_actual_version_edition_and_build_mismatch(self):
        for data in (
            self.archive(version="0.5.1s"),
            self.archive(edition="full"),
            self.archive(build_id="other"),
        ):
            self.assertIn("does not match", self.install_fixture(data)["error"])

    def test_student_install_rejects_checksum_mismatch(self):
        self.assertIn("SHA256 mismatch", self.install_fixture(self.archive(), digest="0" * 64)["error"])

    def test_student_redirect_does_not_contact_second_listener(self):
        from http.server import BaseHTTPRequestHandler, HTTPServer
        from threading import Thread

        visits = []

        class Foreign(BaseHTTPRequestHandler):
            def do_GET(self):
                visits.append(self.path)
                self.send_response(200)
                self.end_headers()

            def log_message(self, *_args):
                pass

        foreign = HTTPServer(("127.0.0.1", 0), Foreign)
        destination = f"http://127.0.0.1:{foreign.server_port}/foreign"

        class Redirect(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(302)
                self.send_header("Location", destination)
                self.end_headers()

            def log_message(self, *_args):
                pass

        source = HTTPServer(("127.0.0.1", 0), Redirect)
        base = f"http://127.0.0.1:{source.server_port}"
        for server in (foreign, source):
            Thread(target=server.serve_forever, daemon=True).start()
        try:
            with (
                patch.object(self_update, "__build_type__", "student"),
                patch.object(self_update, "R2_BASE_URL", base),
                patch.object(self_update, "R2_LATEST_JSON", f"{base}/latest.json"),
            ):
                self.assertIsNone(self_update._check_r2_latest())
                manifest = student_manifest()
                result = download_and_install(
                    manifest["download_url"], manifest["sha256"],
                    expected_version=manifest["version"], expected_build_id=manifest["build_id"],
                )
                self.assertFalse(result["ok"])
                self.assertEqual(visits, [])
        finally:
            for server in (foreign, source):
                server.shutdown()
                server.server_close()

    def test_partial_staging_copy_and_failed_rename_leave_original_directory(self):
        data = self.archive()
        manifest = student_manifest(digest=hashlib.sha256(data).hexdigest())
        for failure in ("staging copy", "rename"):
            with self.subTest(failure=failure), TemporaryDirectory() as tmp:
                pkg = Path(tmp) / "ducky"
                pkg.mkdir()
                (pkg / "original.py").write_text("# fixture")
                response = MagicMock()
                response.read.side_effect = [data, b""]
                response.headers = {}
                response.geturl.return_value = manifest["download_url"]
                response.__enter__.return_value = response
                replace = self_update.os.replace
                calls = []

                def fail_commit(src, dst, calls=calls, replace=replace):
                    calls.append((src, dst))
                    if len(calls) == 2:
                        raise OSError("synthetic rename failure")
                    return replace(src, dst)

                def fail_partial_copy(src, dst):
                    dst.mkdir(parents=True)
                    (dst / "partial.py").write_text("# incomplete")
                    raise OSError("synthetic copy failure")

                injector = (
                    patch.object(self_update.shutil, "copytree", side_effect=fail_partial_copy)
                    if failure == "staging copy" else
                    patch.object(self_update.os, "replace", side_effect=fail_commit)
                )
                with (
                    patch.object(self_update, "__file__", str(pkg / "self_update.py")),
                    patch.object(self_update, "__build_type__", "student"),
                    patch.object(self_update, "_open_student_url", return_value=response),
                    injector,
                ):
                    result = download_and_install(
                        manifest["download_url"], manifest["sha256"],
                        expected_version=manifest["version"], expected_build_id=manifest["build_id"],
                    )
                self.assertFalse(result["ok"])
                self.assertEqual(sorted(p.name for p in pkg.iterdir()), ["original.py"])
                self.assertEqual((pkg / "original.py").read_text(), "# fixture")

    def test_student_install_rejects_downgrade_and_preserves_valid_update(self):
        self.install_fixture(self.archive(version="0.5.1s"), manifest_version="0.5.1")
        self.install_fixture(self.archive(), expect_ok=True)
        # A same-version build ID is still an update, as previously promised.
        self.install_fixture(self.archive(version="0.5.2s"), manifest_version="0.5.2", expect_ok=True)


if __name__ == "__main__":
    unittest.main()
