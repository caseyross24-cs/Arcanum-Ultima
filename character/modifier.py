class Modifier:
    def __init__(self, name, source, target_type, target, value): #e.g. (army_training, background, attribute, charisma, -1)
        self.name = name
        self.source = source
        self.target_type = target_type
        self.target = target
        self.value = value

    def to_dict(self):
        return {
            "name": self.source,
            "source": self.source,
            "target_type": self.target_type,
            "target": self.target,
            "value": self.value
        }