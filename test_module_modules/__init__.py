from sekoia_automation.module import Module
from test_module_modules.models import TestModuleModuleConfiguration


class TestModuleModule(Module):
    configuration: TestModuleModuleConfiguration
