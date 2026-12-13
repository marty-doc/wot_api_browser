# Static script analysis

- Source: scripts/client/gui/impl/lobby/user_missions/hangar_widget/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: bda3c28045340d87fdaa13e18b662dd9bab17385
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 6)
- getUserMissionsConfig — function (line 8)
  - Arguments: manager
- getUserMissionsConfig.battlePassService — assignment (line 15)
- getUserMissionsConfig.eventsService — assignment (line 17)
- getUserMissionsConfig.missionsService — assignment (line 19)
- getUserMissionsConfig.missionsContainerService — assignment (line 21)
- getUserMissionsConfig.userMissionWidgetService — assignment (line 23)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> typing (IMPORTS, line 3)
- __init__ -> helpers.dependency (IMPORTS, line 5)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services (IMPORTS, line 9)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service (IMPORTS, line 10)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services.events_service (IMPORTS, line 11)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service (IMPORTS, line 12)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service (IMPORTS, line 13)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service (IMPORTS, line 14)

## Function and method calls

- getUserMissionsConfig -> BattlePassService (line 15)
- getUserMissionsConfig -> manager.addInstance (line 16)
- getUserMissionsConfig -> EventsService (line 17)
- getUserMissionsConfig -> manager.addInstance (line 18)
- getUserMissionsConfig -> MissionsService (line 19)
- getUserMissionsConfig -> manager.addInstance (line 20)
- getUserMissionsConfig -> MissionsContainerService (line 21)
- getUserMissionsConfig -> manager.addInstance (line 22)
- getUserMissionsConfig -> UserMissionWidgetService (line 23)
- getUserMissionsConfig -> manager.addInstance (line 24)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 4)
- manager.addInstance [LOAD] (line 16)
- manager.addInstance [LOAD] (line 18)
- manager.addInstance [LOAD] (line 20)
- manager.addInstance [LOAD] (line 22)
- manager.addInstance [LOAD] (line 24)

## Control flow and exception handling

- IF in __init__ (line 4)

## Name references

- typing in __init__ (line 4)
- BattlePassService in getUserMissionsConfig (line 15)
- manager in getUserMissionsConfig (line 16)
- IBattlePassService in getUserMissionsConfig (line 16)
- battlePassService in getUserMissionsConfig (line 16)
- EventsService in getUserMissionsConfig (line 17)
- manager in getUserMissionsConfig (line 18)
- IEventsService in getUserMissionsConfig (line 18)
- eventsService in getUserMissionsConfig (line 18)
- MissionsService in getUserMissionsConfig (line 19)
- manager in getUserMissionsConfig (line 20)
- IMissionsService in getUserMissionsConfig (line 20)
- missionsService in getUserMissionsConfig (line 20)
- MissionsContainerService in getUserMissionsConfig (line 21)
- manager in getUserMissionsConfig (line 22)
- IMissionsContainerService in getUserMissionsConfig (line 22)
- missionsContainerService in getUserMissionsConfig (line 22)
- UserMissionWidgetService in getUserMissionsConfig (line 23)
- manager in getUserMissionsConfig (line 24)
- IUserMissionWidgetService in getUserMissionsConfig (line 24)
- userMissionWidgetService in getUserMissionsConfig (line 24)
