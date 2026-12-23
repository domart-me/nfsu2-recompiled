import pathlib
import unittest


JAVA = (pathlib.Path(__file__).resolve().parents[1]
        / 'android/app/src/main/java/com/nfsu2/androidevolved')


class ForkUpdatesTest(unittest.TestCase):
    def test_release_links_and_notes_share_fork_repository(self):
        updates = (JAVA / 'ReleaseUpdates.java').read_text()
        launcher = (JAVA / 'LauncherActivity.java').read_text()
        self.assertIn('"domart-me/nfsu2-recompiled"', updates)
        self.assertIn('API + "/tags/" + releaseTag(version)', updates)
        self.assertIn('ReleaseUpdates.releasePage(version)', launcher)
        self.assertNotIn('codepdbh/nfsu2-recompiled/releases', updates + launcher)

    def test_refresh_does_not_use_upstream_cache(self):
        self.assertIn('getSharedPreferences("nfsu2_fork_release_cache", 0)',
                      (JAVA / 'ReleaseUpdates.java').read_text())


if __name__ == '__main__':
    unittest.main()
