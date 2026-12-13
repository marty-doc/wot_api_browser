# Static script analysis

- Source: scripts/client/fun_random/gui/feature/configs/providers/base_configuration.pyc
- Source type: loose
- Package: 
- SHA-1: 76ff5936ea9243811a265544c6f3c675d062b191
- Status: **BYTECODE_DECOMPILED**
- Module: base_configuration

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- g_configurationsCache — assignment (line 12)
- FunBaseConfigurationProvider — class (line 14)
  - Bases: object
- FunBaseConfigurationProvider._CONFIGURATION_SCHEMA — assignment (line 15)
- FunBaseConfigurationProvider._EMPTY_CONFIGURATION_PATH — assignment (line 16)
- FunBaseConfigurationProvider.__init__ — method (line 18)
  - Arguments: self; overridesPath
- FunBaseConfigurationProvider.__init__.configuration — assignment (line 19)
- FunBaseConfigurationProvider.initConfigurationsCache — classmethod (line 23)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- FunBaseConfigurationProvider.getConfigurationByPath — classmethod (line 27)
  - Arguments: cls; configPath; overridesPath
  - Defaults: Str(s='')
  - Decorators: Name(id='classmethod', ctx=Load())
- FunBaseConfigurationProvider.getConfigurationByPath.cacheKey — assignment (line 30)
- FunBaseConfigurationProvider.getConfigurationByPath.section — assignment (line 34)
- FunBaseConfigurationProvider.getConfigurationByPath.configuration — assignment (line 37)
- FunBaseConfigurationProvider.getConfigurationModel — method (line 43)
  - Arguments: self
- FunBaseConfigurationProvider._getRuntimeConfiguration — method (line 46)
  - Arguments: self

## Imports and inheritance

- base_configuration -> __future__ (IMPORTS, line 2)
- base_configuration -> copy (IMPORTS, line 3)
- base_configuration -> typing (IMPORTS, line 4)
- base_configuration -> ResMgr (IMPORTS, line 5)
- base_configuration -> section2dict (IMPORTS, line 6)
- base_configuration -> dict2model (IMPORTS, line 7)
- base_configuration -> gui.shared.utils.functions (IMPORTS, line 8)
- base_configuration -> soft_exception (IMPORTS, line 9)
- base_configuration -> dict2model (IMPORTS, line 11)
- base_configuration.FunBaseConfigurationProvider -> object (INHERITS, line 14)

## Function and method calls

- FunBaseConfigurationProvider -> schemas.Schema (line 15)
- FunBaseConfigurationProvider.__init__ -> copy.deepcopy (line 19)
- FunBaseConfigurationProvider.__init__ -> self.getConfigurationByPath (line 19)
- FunBaseConfigurationProvider.__init__ -> deepMergeDicts (line 20)
- FunBaseConfigurationProvider.__init__ -> self._getRuntimeConfiguration (line 20)
- FunBaseConfigurationProvider.__init__ -> self._CONFIGURATION_SCHEMA.deserialize (line 21)
- FunBaseConfigurationProvider.initConfigurationsCache -> cls.getConfigurationByPath (line 25)
- FunBaseConfigurationProvider.getConfigurationByPath -> ResMgr.openSection (line 34)
- FunBaseConfigurationProvider.getConfigurationByPath -> SoftException (line 36)
- FunBaseConfigurationProvider.getConfigurationByPath -> format (line 36)
- FunBaseConfigurationProvider.getConfigurationByPath -> section2dict.parse (line 37)
- FunBaseConfigurationProvider.getConfigurationByPath -> deepMergeDicts (line 38)
- FunBaseConfigurationProvider.getConfigurationByPath -> cls.getConfigurationByPath (line 38)
- FunBaseConfigurationProvider.getConfigurationByPath -> ResMgr.purge (line 40)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 10)
- schemas.Schema [LOAD] (line 15)
- copy.deepcopy [LOAD] (line 19)
- self.getConfigurationByPath [LOAD] (line 19)
- self._EMPTY_CONFIGURATION_PATH [LOAD] (line 19)
- self._getRuntimeConfiguration [LOAD] (line 20)
- self._configurationModel [STORE] (line 21)
- self._CONFIGURATION_SCHEMA.deserialize [LOAD] (line 21)
- self._CONFIGURATION_SCHEMA [LOAD] (line 21)
- cls.getConfigurationByPath [LOAD] (line 25)
- cls._EMPTY_CONFIGURATION_PATH [LOAD] (line 25)
- ResMgr.openSection [LOAD] (line 34)
- format [LOAD] (line 36)
- section2dict.parse [LOAD] (line 37)
- cls.getConfigurationByPath [LOAD] (line 38)
- ResMgr.purge [LOAD] (line 40)

## Control flow and exception handling

- IF in base_configuration (line 10)
- ATTRIBUTE_ASSIGNMENT in FunBaseConfigurationProvider.__init__ (line 21)
- GLOBAL in FunBaseConfigurationProvider.getConfigurationByPath (line 29)
- IF in FunBaseConfigurationProvider.getConfigurationByPath (line 31)
- RETURN in FunBaseConfigurationProvider.getConfigurationByPath (line 32)
- IF in FunBaseConfigurationProvider.getConfigurationByPath (line 35)
- RAISE in FunBaseConfigurationProvider.getConfigurationByPath (line 36)
- RETURN in FunBaseConfigurationProvider.getConfigurationByPath (line 41)
- RAISE in FunBaseConfigurationProvider.getConfigurationModel (line 44)
- RAISE in FunBaseConfigurationProvider._getRuntimeConfiguration (line 47)

## Name references

- typing in base_configuration (line 10)
- schemas in FunBaseConfigurationProvider (line 15)
- copy in FunBaseConfigurationProvider.__init__ (line 19)
- self in FunBaseConfigurationProvider.__init__ (line 19)
- self in FunBaseConfigurationProvider.__init__ (line 19)
- overridesPath in FunBaseConfigurationProvider.__init__ (line 19)
- deepMergeDicts in FunBaseConfigurationProvider.__init__ (line 20)
- configuration in FunBaseConfigurationProvider.__init__ (line 20)
- self in FunBaseConfigurationProvider.__init__ (line 20)
- args in FunBaseConfigurationProvider.__init__ (line 20)
- self in FunBaseConfigurationProvider.__init__ (line 21)
- self in FunBaseConfigurationProvider.__init__ (line 21)
- configuration in FunBaseConfigurationProvider.__init__ (line 21)
- cls in FunBaseConfigurationProvider.initConfigurationsCache (line 25)
- cls in FunBaseConfigurationProvider.initConfigurationsCache (line 25)
- configPath in FunBaseConfigurationProvider.getConfigurationByPath (line 30)
- overridesPath in FunBaseConfigurationProvider.getConfigurationByPath (line 30)
- cacheKey in FunBaseConfigurationProvider.getConfigurationByPath (line 31)
- g_configurationsCache in FunBaseConfigurationProvider.getConfigurationByPath (line 31)
- g_configurationsCache in FunBaseConfigurationProvider.getConfigurationByPath (line 32)
- cacheKey in FunBaseConfigurationProvider.getConfigurationByPath (line 32)
- ResMgr in FunBaseConfigurationProvider.getConfigurationByPath (line 34)
- configPath in FunBaseConfigurationProvider.getConfigurationByPath (line 34)
- section in FunBaseConfigurationProvider.getConfigurationByPath (line 35)
- None in FunBaseConfigurationProvider.getConfigurationByPath (line 35)
- SoftException in FunBaseConfigurationProvider.getConfigurationByPath (line 36)
- configPath in FunBaseConfigurationProvider.getConfigurationByPath (line 36)
- section2dict in FunBaseConfigurationProvider.getConfigurationByPath (line 37)
- section in FunBaseConfigurationProvider.getConfigurationByPath (line 37)
- deepMergeDicts in FunBaseConfigurationProvider.getConfigurationByPath (line 38)
- configuration in FunBaseConfigurationProvider.getConfigurationByPath (line 38)
- overridesPath in FunBaseConfigurationProvider.getConfigurationByPath (line 38)
- cls in FunBaseConfigurationProvider.getConfigurationByPath (line 38)
- overridesPath in FunBaseConfigurationProvider.getConfigurationByPath (line 38)
- g_configurationsCache in FunBaseConfigurationProvider.getConfigurationByPath (line 39)
- cacheKey in FunBaseConfigurationProvider.getConfigurationByPath (line 39)
- configuration in FunBaseConfigurationProvider.getConfigurationByPath (line 39)
- ResMgr in FunBaseConfigurationProvider.getConfigurationByPath (line 40)
- configPath in FunBaseConfigurationProvider.getConfigurationByPath (line 40)
- True in FunBaseConfigurationProvider.getConfigurationByPath (line 40)
- configuration in FunBaseConfigurationProvider.getConfigurationByPath (line 41)
- NotImplementedError in FunBaseConfigurationProvider.getConfigurationModel (line 44)
- NotImplementedError in FunBaseConfigurationProvider._getRuntimeConfiguration (line 47)
