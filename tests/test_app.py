"""Smoke-test the saved model and Streamlit UI without running a web server."""
import os
from pathlib import Path
import tempfile
import unittest

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


class SpamDetectorSmokeTest(unittest.TestCase):
    def test_predictions_from_another_working_directory(self):
        original_dir = Path.cwd()
        with tempfile.TemporaryDirectory() as temporary_dir:
            try:
                os.chdir(temporary_dir)
                app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
                self.assertEqual(len(app.exception), 0)

                app.text_input[0].set_value(
                    "WIN a free prize! Text CLAIM now to collect your reward."
                )
                app.button[0].click().run()
                self.assertEqual(len(app.exception), 0)
                self.assertEqual(app.error[0].value, "This is a spam message.")

                app.text_input[0].set_value(
                    "Hey, I'll meet you at the library after class."
                )
                app.button[0].click().run()
                self.assertEqual(len(app.exception), 0)
                self.assertEqual(
                    app.success[0].value, "This is not a spam message (Ham)."
                )

                app.text_input[0].set_value("   ")
                app.button[0].click().run()
                self.assertEqual(len(app.exception), 0)
                self.assertEqual(app.warning[0].value, "Please enter a message first.")
            finally:
                os.chdir(original_dir)


if __name__ == "__main__":
    unittest.main()
