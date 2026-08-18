class ConfigManager:
    _instance = None  
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

    def set_setting(self, key, value):
        self.settings[key] = value

    def get_setting(self, key):
        return self.settings.get(key, None)



if __name__ == "__main__":
    config1 = ConfigManager()
    config1.set_setting("theme", "dark")

    config2 = ConfigManager()  
    print("config1 theme:", config1.get_setting("theme"))
    print("config2 theme:", config2.get_setting("theme"))
    print("Are config1 and config2 the same object?", config1 is config2)