# Static script analysis

- Source: scripts/client/gui/impl/lobby/crew/container_vews/service_record/controller.pyc
- Source type: loose
- Package: 
- SHA-1: 9c6e2bcae1741751516054a9db99af1361c81b31
- Status: **BYTECODE_DECOMPILED**
- Module: controller

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ServiceRecordInteractionController — class (line 11)
  - Bases: BasePersonalCaseController
- ServiceRecordInteractionController._getEventsProvider — method (line 13)
  - Arguments: self
- ServiceRecordInteractionController._getEvents — method (line 16)
  - Arguments: self
- ServiceRecordInteractionController._onCacheResync — method (line 19)
  - Arguments: self; reason; _
- ServiceRecordInteractionController._onCacheResync.tankman — assignment (line 23)
- ServiceRecordInteractionController.onChangeTankman — method (line 29)
  - Arguments: self; tankmanID

## Imports and inheritance

- controller -> typing (IMPORTS, line 2)
- controller -> Event (IMPORTS, line 3)
- controller -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller (IMPORTS, line 4)
- controller -> gui.impl.lobby.crew.container_vews.common.base_personal_case_events (IMPORTS, line 5)
- controller -> gui.shared.items_cache (IMPORTS, line 6)
- controller -> typing (IMPORTS, line 8)
- controller -> gui.impl.lobby.container_views.base.events (IMPORTS, line 9)
- controller.ServiceRecordInteractionController -> BasePersonalCaseController (INHERITS, line 11)

## Function and method calls

- ServiceRecordInteractionController._getEventsProvider -> BasePersonalCaseComponentViewEvents (line 14)
- ServiceRecordInteractionController._getEvents -> super()._getEvents (line 17)
- ServiceRecordInteractionController._getEvents -> super (line 17)
- ServiceRecordInteractionController._onCacheResync -> self.itemsCache.items.getTankman (line 23)
- ServiceRecordInteractionController._onCacheResync -> self.onChangeTankman (line 26)
- ServiceRecordInteractionController.onChangeTankman -> self.context.update (line 30)
- ServiceRecordInteractionController.onChangeTankman -> self.refresh (line 31)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- super()._getEvents [LOAD] (line 17)
- self.itemsCache.onSyncCompleted [LOAD] (line 17)
- self.itemsCache [LOAD] (line 17)
- self._onCacheResync [LOAD] (line 17)
- CACHE_SYNC_REASON.STATS_RESYNC [LOAD] (line 20)
- CACHE_SYNC_REASON.SHOW_GUI [LOAD] (line 20)
- self.itemsCache.items.getTankman [LOAD] (line 23)
- self.itemsCache.items [LOAD] (line 23)
- self.itemsCache [LOAD] (line 23)
- self.view.context.tankman.invID [LOAD] (line 23)
- self.view.context.tankman [LOAD] (line 23)
- self.view.context [LOAD] (line 23)
- self.view [LOAD] (line 23)
- self.onChangeTankman [LOAD] (line 26)
- tankman.invID [LOAD] (line 26)
- self.context.update [LOAD] (line 30)
- self.context [LOAD] (line 30)
- self.refresh [LOAD] (line 31)

## Control flow and exception handling

- IF in controller (line 7)
- RETURN in ServiceRecordInteractionController._getEventsProvider (line 14)
- RETURN in ServiceRecordInteractionController._getEvents (line 17)
- IF in ServiceRecordInteractionController._onCacheResync (line 20)
- RETURN in ServiceRecordInteractionController._onCacheResync (line 21)
- IF in ServiceRecordInteractionController._onCacheResync (line 24)
- RETURN in ServiceRecordInteractionController._onCacheResync (line 25)
- RETURN in ServiceRecordInteractionController._onCacheResync (line 27)

## Name references

- typing in controller (line 7)
- BasePersonalCaseComponentViewEvents in ServiceRecordInteractionController._getEventsProvider (line 14)
- super in ServiceRecordInteractionController._getEvents (line 17)
- ServiceRecordInteractionController in ServiceRecordInteractionController._getEvents (line 17)
- self in ServiceRecordInteractionController._getEvents (line 17)
- self in ServiceRecordInteractionController._getEvents (line 17)
- self in ServiceRecordInteractionController._getEvents (line 17)
- reason in ServiceRecordInteractionController._onCacheResync (line 20)
- CACHE_SYNC_REASON in ServiceRecordInteractionController._onCacheResync (line 20)
- CACHE_SYNC_REASON in ServiceRecordInteractionController._onCacheResync (line 20)
- self in ServiceRecordInteractionController._onCacheResync (line 23)
- self in ServiceRecordInteractionController._onCacheResync (line 23)
- tankman in ServiceRecordInteractionController._onCacheResync (line 24)
- None in ServiceRecordInteractionController._onCacheResync (line 24)
- self in ServiceRecordInteractionController._onCacheResync (line 26)
- tankman in ServiceRecordInteractionController._onCacheResync (line 26)
- self in ServiceRecordInteractionController.onChangeTankman (line 30)
- tankmanID in ServiceRecordInteractionController.onChangeTankman (line 30)
- self in ServiceRecordInteractionController.onChangeTankman (line 31)
