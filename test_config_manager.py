import unittest
from config_manager import ConfigManager


class TestConfigManager(unittest.TestCase):

    def test_singleton_same_instance(self):
        # Test Case 1: two "different" ConfigManager() calls
        # should actually give the same object
        config1 = ConfigManager()
        config2 = ConfigManager()
        self.assertIs(config1, config2)

    def test_set_and_get_setting(self):
        # Test Case 2: setting a value should be retrievable
        config = ConfigManager()
        config.set_setting("language", "Filipino")
        self.assertEqual(config.get_setting("language"), "Filipino")

    def test_shared_state_across_instances(self):
        # Test Case 3: a setting changed in one "instance"
        # should also show up in another, since they are really the same object
        config1 = ConfigManager()
        config1.set_setting("volume", 50)

        config2 = ConfigManager()
        self.assertEqual(config2.get_setting("volume"), 50)


if __name__ == "__main__":
    unittest.main()