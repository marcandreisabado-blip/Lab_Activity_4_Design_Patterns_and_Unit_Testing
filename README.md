# Lab Activity 4: Design Patterns and Unit Testing

This program demonstrates the Singleton design pattern.

Why Singleton fits this problem:
Config settings should be shared and consistent across a program.
If every part of the app made its own config object, settings could
end up different or conflicting in different places.
Singleton makes sure only ONE ConfigManager object ever exists,
so everyone reads and writes the same settings.

Files:
config_manager.py - contains the ConfigManager class (the pattern).
test_config_manager.py - contains the unit tests for ConfigManager.

How to run:
1. Open Anaconda Prompt
2. Type: conda activate lab4env
3. Go to this folder
4. Type: python -m unittest test_config_manager.py -v

All 3 tests should pass and show OK.