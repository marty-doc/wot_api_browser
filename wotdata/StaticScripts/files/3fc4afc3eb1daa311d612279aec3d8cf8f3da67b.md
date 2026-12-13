# Static script analysis

- Source: scripts/client/fun_random/gui/impl/lobby/feature/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 9cecd4e61f5ccfb9606c3c71ea16c85bc8eced36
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

- getStateMachineRegistrators — function (line 11)
- getContextMenuHandlers — function (line 16)
- getViewSettings — function (line 20)
- getBusinessHandlers — function (line 26)
- FunRandomBusinessHandler — class (line 30)
  - Bases: PackageBusinessHandler
- FunRandomBusinessHandler.__init__ — method (line 32)
  - Arguments: self
- FunRandomBusinessHandler.__init__.listeners — assignment (line 33)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> frameworks.wulf (IMPORTS, line 3)
- __init__ -> gui.app_loader (IMPORTS, line 4)
- __init__ -> gui.Scaleform.genConsts.FUNRANDOM_ALIASES (IMPORTS, line 5)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 6)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 7)
- __init__ -> gui.Scaleform.framework.package_layout (IMPORTS, line 8)
- __init__ -> gui.shared (IMPORTS, line 9)
- __init__ -> fun_random.gui.impl.lobby.feature.states (IMPORTS, line 12)
- __init__ -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view (IMPORTS, line 21)
- __init__ -> fun_random.gui.impl.lobby.feature.fun_random_progression_view (IMPORTS, line 22)
- __init__.FunRandomBusinessHandler -> PackageBusinessHandler (INHERITS, line 30)

## Function and method calls

- getViewSettings -> ViewSettings (line 23)
- getViewSettings -> ViewSettings (line 23)
- getBusinessHandlers -> FunRandomBusinessHandler (line 27)
- FunRandomBusinessHandler.__init__ -> super().__init__ (line 34)
- FunRandomBusinessHandler.__init__ -> super (line 34)

## Attribute access

- FUNRANDOM_ALIASES.FUN_POST_BATTLE_RESULTS [LOAD] (line 23)
- WindowLayer.SUB_VIEW [LOAD] (line 23)
- FUNRANDOM_ALIASES.FUN_POST_BATTLE_RESULTS [LOAD] (line 23)
- ScopeTemplates.LOBBY_SUB_SCOPE [LOAD] (line 23)
- FUNRANDOM_ALIASES.FUN_PROGRESSION [LOAD] (line 23)
- WindowLayer.SUB_VIEW [LOAD] (line 23)
- FUNRANDOM_ALIASES.FUN_PROGRESSION [LOAD] (line 23)
- ScopeTemplates.LOBBY_SUB_SCOPE [LOAD] (line 23)
- FUNRANDOM_ALIASES.FUN_POST_BATTLE_RESULTS [LOAD] (line 33)
- self.loadView [LOAD] (line 33)
- FUNRANDOM_ALIASES.FUN_PROGRESSION [LOAD] (line 33)
- self.loadView [LOAD] (line 33)
- super().__init__ [LOAD] (line 34)
- app_settings.APP_NAME_SPACE.SF_LOBBY [LOAD] (line 34)
- app_settings.APP_NAME_SPACE [LOAD] (line 34)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 34)

## Control flow and exception handling

- RETURN in getStateMachineRegistrators (line 13)
- RETURN in getContextMenuHandlers (line 17)
- RETURN in getViewSettings (line 23)
- RETURN in getBusinessHandlers (line 27)

## Name references

- registerStates in getStateMachineRegistrators (line 13)
- registerTransitions in getStateMachineRegistrators (line 13)
- ViewSettings in getViewSettings (line 23)
- FUNRANDOM_ALIASES in getViewSettings (line 23)
- FunPostBattleResultsWindow in getViewSettings (line 23)
- WindowLayer in getViewSettings (line 23)
- FUNRANDOM_ALIASES in getViewSettings (line 23)
- ScopeTemplates in getViewSettings (line 23)
- ViewSettings in getViewSettings (line 23)
- FUNRANDOM_ALIASES in getViewSettings (line 23)
- FunRandomProgressionWindow in getViewSettings (line 23)
- WindowLayer in getViewSettings (line 23)
- FUNRANDOM_ALIASES in getViewSettings (line 23)
- ScopeTemplates in getViewSettings (line 23)
- FunRandomBusinessHandler in getBusinessHandlers (line 27)
- FUNRANDOM_ALIASES in FunRandomBusinessHandler.__init__ (line 33)
- self in FunRandomBusinessHandler.__init__ (line 33)
- FUNRANDOM_ALIASES in FunRandomBusinessHandler.__init__ (line 33)
- self in FunRandomBusinessHandler.__init__ (line 33)
- super in FunRandomBusinessHandler.__init__ (line 34)
- FunRandomBusinessHandler in FunRandomBusinessHandler.__init__ (line 34)
- self in FunRandomBusinessHandler.__init__ (line 34)
- listeners in FunRandomBusinessHandler.__init__ (line 34)
- app_settings in FunRandomBusinessHandler.__init__ (line 34)
- EVENT_BUS_SCOPE in FunRandomBusinessHandler.__init__ (line 34)
