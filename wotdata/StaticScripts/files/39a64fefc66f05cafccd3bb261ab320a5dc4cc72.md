# Static script analysis

- Source: scripts/client/services_config.pyc
- Source type: loose
- Package: 
- SHA-1: 71d670cd9105285c4a9cbb306c1a6ed1d5de7c97
- Status: **BYTECODE_DECOMPILED**
- Module: services_config

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 4)
- _logger — assignment (line 5)
- getClientServicesConfig — function (line 7)
  - Arguments: manager

## Imports and inheritance

- services_config -> __future__ (IMPORTS, line 2)
- services_config -> logging (IMPORTS, line 3)
- services_config -> account_helpers (IMPORTS, line 8)
- services_config -> connection_mgr (IMPORTS, line 9)
- services_config -> MapActivities (IMPORTS, line 10)
- services_config -> dyn_objects_cache (IMPORTS, line 11)
- services_config -> gui (IMPORTS, line 12)
- services_config -> gameplay (IMPORTS, line 13)
- services_config -> helpers (IMPORTS, line 14)
- services_config -> uilogging (IMPORTS, line 15)
- services_config -> festivity (IMPORTS, line 16)
- services_config -> vehicle_systems.appearance_cache (IMPORTS, line 17)
- services_config -> skeletons.connection_mgr (IMPORTS, line 18)
- services_config -> skeletons.map_activities (IMPORTS, line 19)
- services_config -> skeletons.dynamic_objects_cache (IMPORTS, line 20)
- services_config -> skeletons.vehicle_appearance_cache (IMPORTS, line 21)
- services_config -> system_events (IMPORTS, line 22)
- services_config -> gui (IMPORTS, line 34)
- services_config -> tutorial (IMPORTS, line 37)
- services_config -> helpers (IMPORTS, line 40)
- services_config -> helpers (IMPORTS, line 43)

## Function and method calls

- services_config -> logging.getLogger (line 5)
- getClientServicesConfig -> manager.addInstance (line 23)
- getClientServicesConfig -> connection_mgr.ConnectionManager (line 23)
- getClientServicesConfig -> manager.addInstance (line 24)
- getClientServicesConfig -> MapActivities.MapActivities (line 24)
- getClientServicesConfig -> manager.addInstance (line 25)
- getClientServicesConfig -> dyn_objects_cache.BattleDynamicObjectsCache (line 25)
- getClientServicesConfig -> manager.addInstance (line 26)
- getClientServicesConfig -> AppearanceCache (line 26)
- getClientServicesConfig -> manager.addConfig (line 27)
- getClientServicesConfig -> manager.addConfig (line 28)
- getClientServicesConfig -> manager.addConfig (line 29)
- getClientServicesConfig -> g_systemEvents.onFestivityConfigReady (line 30)
- getClientServicesConfig -> manager.addConfig (line 31)
- getClientServicesConfig -> manager.addConfig (line 32)
- getClientServicesConfig -> manager.addConfig (line 33)
- getClientServicesConfig -> GUI_SETTINGS.isGuiEnabled (line 35)
- getClientServicesConfig -> _logger.exception (line 39)
- getClientServicesConfig -> manager.addConfig (line 44)

## Attribute access

- logging.getLogger [LOAD] (line 5)
- manager.addInstance [LOAD] (line 23)
- connection_mgr.ConnectionManager [LOAD] (line 23)
- manager.addInstance [LOAD] (line 24)
- MapActivities.MapActivities [LOAD] (line 24)
- manager.addInstance [LOAD] (line 25)
- dyn_objects_cache.BattleDynamicObjectsCache [LOAD] (line 25)
- manager.addInstance [LOAD] (line 26)
- manager.addConfig [LOAD] (line 27)
- account_helpers.getAccountHelpersConfig [LOAD] (line 27)
- manager.addConfig [LOAD] (line 28)
- gameplay.getGameplayConfig [LOAD] (line 28)
- manager.addConfig [LOAD] (line 29)
- festivity.getFestivityConfig [LOAD] (line 29)
- g_systemEvents.onFestivityConfigReady [LOAD] (line 30)
- manager.addConfig [LOAD] (line 31)
- gui.getGuiServicesConfig [LOAD] (line 31)
- manager.addConfig [LOAD] (line 32)
- uilogging.getUILoggingConfig [LOAD] (line 32)
- manager.addConfig [LOAD] (line 33)
- helpers.getHelperServicesConfig [LOAD] (line 33)
- GUI_SETTINGS.isGuiEnabled [LOAD] (line 35)
- _logger.exception [LOAD] (line 39)
- manager.addConfig [LOAD] (line 44)
- tutorial.getTutorialConfig [LOAD] (line 44)

## Control flow and exception handling

- IF in getClientServicesConfig (line 35)
- TRY_EXCEPT in getClientServicesConfig (line 36)
- EXCEPT in getClientServicesConfig (line 38)

## Name references

- logging in services_config (line 5)
- __name__ in services_config (line 5)
- manager in getClientServicesConfig (line 23)
- IConnectionManager in getClientServicesConfig (line 23)
- connection_mgr in getClientServicesConfig (line 23)
- manager in getClientServicesConfig (line 24)
- IMapActivities in getClientServicesConfig (line 24)
- MapActivities in getClientServicesConfig (line 24)
- manager in getClientServicesConfig (line 25)
- IBattleDynamicObjectsCache in getClientServicesConfig (line 25)
- dyn_objects_cache in getClientServicesConfig (line 25)
- manager in getClientServicesConfig (line 26)
- IAppearanceCache in getClientServicesConfig (line 26)
- AppearanceCache in getClientServicesConfig (line 26)
- manager in getClientServicesConfig (line 27)
- account_helpers in getClientServicesConfig (line 27)
- manager in getClientServicesConfig (line 28)
- gameplay in getClientServicesConfig (line 28)
- manager in getClientServicesConfig (line 29)
- festivity in getClientServicesConfig (line 29)
- g_systemEvents in getClientServicesConfig (line 30)
- manager in getClientServicesConfig (line 30)
- manager in getClientServicesConfig (line 31)
- gui in getClientServicesConfig (line 31)
- manager in getClientServicesConfig (line 32)
- uilogging in getClientServicesConfig (line 32)
- manager in getClientServicesConfig (line 33)
- helpers in getClientServicesConfig (line 33)
- GUI_SETTINGS in getClientServicesConfig (line 35)
- ImportError in getClientServicesConfig (line 38)
- _logger in getClientServicesConfig (line 39)
- manager in getClientServicesConfig (line 44)
- tutorial in getClientServicesConfig (line 44)
