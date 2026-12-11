from unicodedata import combining, normalize

from django.apps import AppConfig
from django.db.backends.signals import connection_created
from django.db.models import Func


def fold_search(value):
    normalized = normalize("NFD", value.casefold().replace("đ", "d"))
    return "".join(character for character in normalized if not combining(character))


class FoldSearch(Func):
    function = "fold_search"


def install_search_function(sender, connection, **kwargs):
    if connection.vendor == "sqlite":
        connection.connection.create_function("fold_search", 1, fold_search, deterministic=True)


class CirculationConfig(AppConfig):
    name = "circulation"

    def ready(self):
        connection_created.connect(install_search_function)
