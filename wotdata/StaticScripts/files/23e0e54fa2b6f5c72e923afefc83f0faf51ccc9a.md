# Static script analysis

- Source: scripts/client/grinch_progression/gui/impl/lobby/__init__.py
- Source type: loose
- Package: 
- SHA-1: 49aed3bd6a412cff8348bd2f6fea790a7b7f52c4
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getStateMachineRegistrators — function (line 13)
- getViewSettings — function (line 18)
- getBusinessHandlers — function (line 22)
- GrinchProgressionLobbyBusinessHandler — class (line 26)
  - Bases: PackageBusinessHandler
- GrinchProgressionLobbyBusinessHandler.__init__ — method (line 28)
  - Arguments: self
- GrinchProgressionLobbyBusinessHandler.__init__.listeners — assignment (line 29)
- getContextMenuHandlers — function (line 33)
- registerGrinchProgressionAwardFormatters — function (line 37)
- registerGrinchProgressionAwardFormatters.formatter — assignment (line 40)
- registerGrinchProgressionAwardFormatters.formatters — assignment (line 41)
- registerGrinchProgressionBonusPackers — function (line 48)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> frameworks.wulf (IMPORTS, line 3)
- __init__ -> grinch_progression.gui.impl.lobby.views.game_board (IMPORTS, line 4)
- __init__ -> grinch_progression.gui.impl.lobby.views.info_view (IMPORTS, line 5)
- __init__ -> gui.app_loader (IMPORTS, line 6)
- __init__ -> gui.Scaleform.daapi.settings.views (IMPORTS, line 7)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 8)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 9)
- __init__ -> gui.Scaleform.framework.package_layout (IMPORTS, line 10)
- __init__ -> gui.shared (IMPORTS, line 11)
- __init__ -> grinch_progression.gui.impl.lobby.states (IMPORTS, line 14)
- __init__.GrinchProgressionLobbyBusinessHandler -> PackageBusinessHandler (INHERITS, line 26)
- __init__ -> gui.Scaleform.daapi.view.lobby.missions.missions_helper (IMPORTS, line 38)
- __init__ -> grinch_progression.gui.server_events.awards_formatters (IMPORTS, line 39)
- __init__ -> gui.shared.system_factory (IMPORTS, line 49)
- __init__ -> grinch_progression.gui.server_events.mission_progress_bonus_packer (IMPORTS, line 50)

## Function and method calls

- getViewSettings -> ViewSettings (line 19)
- getViewSettings -> ViewSettings (line 19)
- getBusinessHandlers -> tuple (line 23)
- getBusinessHandlers -> GrinchProgressionLobbyBusinessHandler (line 23)
- GrinchProgressionLobbyBusinessHandler.__init__ -> super().__init__ (line 30)
- GrinchProgressionLobbyBusinessHandler.__init__ -> super (line 30)
- registerGrinchProgressionAwardFormatters -> GrinchTokenFormatter (line 40)
- registerGrinchProgressionAwardFormatters -> getCardAwardsFormatter().addFormatter (line 43)
- registerGrinchProgressionAwardFormatters -> getCardAwardsFormatter (line 43)
- registerGrinchProgressionAwardFormatters -> getDetailedCardAwardsFormatter().addFormatter (line 44)
- registerGrinchProgressionAwardFormatters -> getDetailedCardAwardsFormatter (line 44)
- registerGrinchProgressionAwardFormatters -> getMissionAwardsFormatter().addFormatter (line 45)
- registerGrinchProgressionAwardFormatters -> getMissionAwardsFormatter (line 45)
- registerGrinchProgressionBonusPackers -> registerBonusPackers (line 51)
- registerGrinchProgressionBonusPackers -> GrinchTokenBonusUIPacker (line 51)

## Attribute access

- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD [LOAD] (line 19)
- WindowLayer.SUB_VIEW [LOAD] (line 19)
- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD [LOAD] (line 19)
- ScopeTemplates.LOBBY_SUB_SCOPE [LOAD] (line 19)
- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD_INFO [LOAD] (line 19)
- WindowLayer.SUB_VIEW [LOAD] (line 19)
- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD_INFO [LOAD] (line 19)
- ScopeTemplates.LOBBY_SUB_SCOPE [LOAD] (line 19)
- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD [LOAD] (line 29)
- self.loadViewByCtxEvent [LOAD] (line 29)
- VIEW_ALIAS.HOLIDAY_OPS_GAMEBOARD_INFO [LOAD] (line 29)
- self.loadViewByCtxEvent [LOAD] (line 29)
- super().__init__ [LOAD] (line 30)
- app_settings.APP_NAME_SPACE.SF_LOBBY [LOAD] (line 30)
- app_settings.APP_NAME_SPACE [LOAD] (line 30)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 30)
- getCardAwardsFormatter().addFormatter [LOAD] (line 43)
- getDetailedCardAwardsFormatter().addFormatter [LOAD] (line 44)
- getMissionAwardsFormatter().addFormatter [LOAD] (line 45)

## Control flow and exception handling

- RETURN in getStateMachineRegistrators (line 15)
- RETURN in getViewSettings (line 19)
- RETURN in getBusinessHandlers (line 23)
- RETURN in getContextMenuHandlers (line 34)

## Name references

- registerStates in getStateMachineRegistrators (line 15)
- registerTransitions in getStateMachineRegistrators (line 15)
- ViewSettings in getViewSettings (line 19)
- VIEW_ALIAS in getViewSettings (line 19)
- GameBoardWindow in getViewSettings (line 19)
- WindowLayer in getViewSettings (line 19)
- VIEW_ALIAS in getViewSettings (line 19)
- ScopeTemplates in getViewSettings (line 19)
- ViewSettings in getViewSettings (line 19)
- VIEW_ALIAS in getViewSettings (line 19)
- GameBoardInfoWindow in getViewSettings (line 19)
- WindowLayer in getViewSettings (line 19)
- VIEW_ALIAS in getViewSettings (line 19)
- ScopeTemplates in getViewSettings (line 19)
- tuple in getBusinessHandlers (line 23)
- GrinchProgressionLobbyBusinessHandler in getBusinessHandlers (line 23)
- VIEW_ALIAS in GrinchProgressionLobbyBusinessHandler.__init__ (line 29)
- self in GrinchProgressionLobbyBusinessHandler.__init__ (line 29)
- VIEW_ALIAS in GrinchProgressionLobbyBusinessHandler.__init__ (line 29)
- self in GrinchProgressionLobbyBusinessHandler.__init__ (line 29)
- super in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- GrinchProgressionLobbyBusinessHandler in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- self in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- listeners in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- app_settings in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- EVENT_BUS_SCOPE in GrinchProgressionLobbyBusinessHandler.__init__ (line 30)
- GrinchTokenFormatter in registerGrinchProgressionAwardFormatters (line 40)
- formatter in registerGrinchProgressionAwardFormatters (line 41)
- formatter in registerGrinchProgressionAwardFormatters (line 42)
- getCardAwardsFormatter in registerGrinchProgressionAwardFormatters (line 43)
- formatters in registerGrinchProgressionAwardFormatters (line 43)
- getDetailedCardAwardsFormatter in registerGrinchProgressionAwardFormatters (line 44)
- formatters in registerGrinchProgressionAwardFormatters (line 44)
- getMissionAwardsFormatter in registerGrinchProgressionAwardFormatters (line 45)
- formatters in registerGrinchProgressionAwardFormatters (line 45)
- registerBonusPackers in registerGrinchProgressionBonusPackers (line 51)
- GrinchTokenBonusUIPacker in registerGrinchProgressionBonusPackers (line 51)
