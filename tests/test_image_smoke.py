"""What the image smoke test promises, checked without Docker."""
import json
import subprocess
import unittest
from unittest import mock

from scripts import image_smoke


class ImageSmokeTests(unittest.TestCase):
    def test_the_version_comes_from_the_source(self):
        self.assertRegex(image_smoke.source_version(), r"^\d+\.\d+\.\d+$")

    def test_a_container_that_stopped_is_not_waited_for(self):
        state = json.dumps({"Status": "exited", "Health": {"Status": "unhealthy"}})
        with mock.patch.object(image_smoke, "docker", side_effect=[state, "the last lines"]) as docker:
            with self.assertRaisesRegex(RuntimeError, "the last lines"):
                image_smoke.wait_until_healthy("name", pause=0)
        self.assertEqual(docker.call_count, 2)

    def test_everything_is_removed_after_a_failure(self):
        calls = []

        def fail(command, **options):
            calls.append(command)
            if command[1] == "build":
                raise subprocess.CalledProcessError(1, command)

        with mock.patch.object(subprocess, "run", fail), self.assertRaises(subprocess.CalledProcessError):
            image_smoke.run()
        self.assertEqual([command[1] for command in calls], ["build", "rm", "rmi"])


if __name__ == "__main__":
    unittest.main()
