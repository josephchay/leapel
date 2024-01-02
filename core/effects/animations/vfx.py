class VFX:
    def __init__(self, base_path):
        self.base_path = base_path
        self._effects = {}

    def add(self, name, of_type, group: list = None) -> None:
        """
        Add a list of effect objects to the appropriate category in the effects dictionary.

        :param name: The ID of the effect
        :param of_type: The type of effect
        :param group: The list of effect objects. If None, an empty list is added.
        :return: None
        """

        if name not in self._effects:
            raise ValueError(f"Invalid effect ID: {name}.")
        if of_type not in self._effects[name]:
            raise ValueError(f"Invalid effect type: {of_type}.")

        self._effects[name][of_type] = list(group)

    def __getitem__(self, name) -> list:
        """
        Get the dict of effects under the given name.

        :param name: The ID of the effect
        :return: list
        """

        return self._effects[name]
