# Standard Library
import sys

# AA Corptools Dashboard
from ct_dashboard import __title__
from ct_dashboard.providers import AppLogger, logger
from ct_dashboard.tests import NoSocketsTestCase


class TestAppLogger(NoSocketsTestCase):
    def test_logger_is_app_logger(self):
        """
        Test should provide the shared AppLogger with the app title as prefix.
        """
        self.assertIsInstance(logger, AppLogger)
        self.assertEqual(logger.prefix, __title__)
        self.assertEqual(logger.logger.name, "ct_dashboard.providers")

    def test_process_adds_prefix(self):
        """
        Test should prefix log messages with the app title.
        """
        msg, kwargs = logger.process("Hello World", {"extra": {"a": 1}})

        self.assertEqual(msg, f"[{__title__}] Hello World")
        self.assertEqual(kwargs, {"extra": {"a": 1}})

    def test_should_name_entry_after_calling_module(self):
        # when
        with self.assertLogs(logger.logger, level="INFO") as logs:
            logger.info("Queued %s updates", 1)
            line = sys._getframe().f_lineno - 1
        # then
        record = logs.records[0]
        self.assertEqual(record.name, __name__)
        self.assertEqual(record.lineno, line)
        self.assertEqual(record.getMessage(), f"[{__title__}] Queued 1 updates")

    def test_should_keep_name_for_callers_outside_the_app(self):
        # given
        code = compile("logger.warning('outside')", "/other/module.py", "exec")
        # when
        with self.assertLogs(logger.logger, level="WARNING") as logs:
            exec(code, {"logger": logger})
        # then
        self.assertEqual(logs.records[0].name, "ct_dashboard.providers")
