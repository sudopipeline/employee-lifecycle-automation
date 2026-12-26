from abc import ABC, abstractmethod


class IdentityProvider(ABC):

    @abstractmethod
    def create_user(self, email, first_name, last_name):
        pass

    @abstractmethod
    def assign_group(self, email, group):
        pass

    @abstractmethod
    def remove_group(self, email, group):
        pass

    @abstractmethod
    def suspend_user(self, email):
        pass

    @abstractmethod
    def revoke_sessions(self, email):
        pass
