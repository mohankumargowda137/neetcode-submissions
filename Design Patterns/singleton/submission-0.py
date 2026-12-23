class Singleton:
    _instance =  None

    # In python consider this method as the 'getInstance'
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value: str = None):
        if value:
            self.value = value
        

    def getValue(self) -> str:
        return self.value

    def setValue(self, value: str):
        self.value = value