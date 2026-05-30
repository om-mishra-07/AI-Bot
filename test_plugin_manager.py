from jarvis.core.dispatcher import Dispatcher
from jarvis.plugins.plugin_manager import PluginManager


def test_plugin_manager_loads_example_plugin():
    manager = PluginManager(Dispatcher())
    loaded = manager.load_all()
    assert any(name == "example-plugin" for name in loaded)
