# Static script analysis

- Source: scripts/client/gui/winback/winback_helpers.py
- Source type: loose
- Package: 
- SHA-1: eb52971c10c296beaf5d907ad1535910c001bb4c
- Status: **SOURCE_PARSED**
- Module: winback_helpers

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- leaveWinbackMode — function (line 13)
  - Arguments: reason; showConfirmDialog; callback
  - Defaults: Name(id='False', ctx=Load()); Name(id='None', ctx=Load())
  - Decorators: Name(id='adisp_process', ctx=Load())
- leaveWinbackMode.confirmDialog — assignment (line 16)
- leaveWinbackMode.confirmDialog — assignment (line 18)
- leaveWinbackMode.result — assignment (line 19)
- selectRandom — function (line 25)
  - Decorators: Name(id='adisp_process', ctx=Load())
- selectRandom.prbDispatcher — assignment (line 28)
- getWinbackSetting — function (line 35)
  - Arguments: settingName
- setWinbackSetting — function (line 39)
  - Arguments: settingName; settingValue
- setWinbackSetting.settings — assignment (line 40)
- getQuestsFormatterBonusType — function (line 45)
- getQuestsFormatterBonusType.winbackController — assignment (line 47)

## Imports and inheritance

- winback_helpers -> account_helpers (IMPORTS, line 2)
- winback_helpers -> account_helpers.AccountSettings (IMPORTS, line 3)
- winback_helpers -> adisp (IMPORTS, line 4)
- winback_helpers -> constants (IMPORTS, line 5)
- winback_helpers -> gui.impl.gen (IMPORTS, line 6)
- winback_helpers -> gui.impl.lobby.winback.winback_leave_mode_dialog_view (IMPORTS, line 7)
- winback_helpers -> gui.prb_control.entities.base.ctx (IMPORTS, line 8)
- winback_helpers -> gui.prb_control.settings (IMPORTS, line 9)
- winback_helpers -> gui.shared (IMPORTS, line 10)
- winback_helpers -> helpers (IMPORTS, line 11)
- winback_helpers -> gui.shared.gui_items.processors.winback (IMPORTS, line 15)
- winback_helpers -> gui.prb_control.dispatcher (IMPORTS, line 27)
- winback_helpers -> skeletons.gui.game_control (IMPORTS, line 46)

## Function and method calls

- leaveWinbackMode -> WinbackTurnOffBattlesProcessor().request (line 19)
- leaveWinbackMode -> WinbackTurnOffBattlesProcessor (line 19)
- leaveWinbackMode -> callback (line 21)
- selectRandom -> g_prbLoader.getDispatcher (line 28)
- selectRandom -> prbDispatcher.doSelectAction (line 30)
- selectRandom -> PrbAction (line 30)
- selectRandom -> g_eventBus.handleEvent (line 31)
- selectRandom -> events.DestroyGuiImplViewEvent (line 31)
- selectRandom -> R.views.lobby.mode_selector.ModeSelectorView (line 31)
- getWinbackSetting -> AccountSettings.getSettings().get (line 36)
- getWinbackSetting -> AccountSettings.getSettings (line 36)
- setWinbackSetting -> AccountSettings.getSettings (line 40)
- setWinbackSetting -> settings.update (line 41)
- setWinbackSetting -> AccountSettings.setSettings (line 42)
- getQuestsFormatterBonusType -> dependency.instance (line 47)
- getQuestsFormatterBonusType -> winbackController.isModeAvailable (line 48)

## Attribute access

- WinbackTurnOffBattlesProcessor().request [LOAD] (line 19)
- result.success [LOAD] (line 20)
- g_prbLoader.getDispatcher [LOAD] (line 28)
- prbDispatcher.doSelectAction [LOAD] (line 30)
- PREBATTLE_ACTION_NAME.RANDOM [LOAD] (line 30)
- g_eventBus.handleEvent [LOAD] (line 31)
- events.DestroyGuiImplViewEvent [LOAD] (line 31)
- R.views.lobby.mode_selector.ModeSelectorView [LOAD] (line 31)
- R.views.lobby.mode_selector [LOAD] (line 31)
- R.views.lobby [LOAD] (line 31)
- R.views [LOAD] (line 31)
- AccountSettings.getSettings().get [LOAD] (line 36)
- AccountSettings.getSettings [LOAD] (line 36)
- Winback.WINBACK_SETTINGS [LOAD] (line 36)
- AccountSettings.getSettings [LOAD] (line 40)
- Winback.WINBACK_SETTINGS [LOAD] (line 40)
- settings.update [LOAD] (line 41)
- AccountSettings.setSettings [LOAD] (line 42)
- Winback.WINBACK_SETTINGS [LOAD] (line 42)
- dependency.instance [LOAD] (line 47)
- winbackController.isModeAvailable [LOAD] (line 48)
- ARENA_BONUS_TYPE.WINBACK [LOAD] (line 49)
- ARENA_BONUS_TYPE.REGULAR [LOAD] (line 50)

## Control flow and exception handling

- IF in leaveWinbackMode (line 17)
- YIELD in leaveWinbackMode (line 19)
- IF in leaveWinbackMode (line 20)
- RETURN in leaveWinbackMode (line 22)
- IF in selectRandom (line 29)
- YIELD in selectRandom (line 30)
- RETURN in selectRandom (line 32)
- RETURN in getWinbackSetting (line 36)
- IF in getQuestsFormatterBonusType (line 48)
- RETURN in getQuestsFormatterBonusType (line 49)
- RETURN in getQuestsFormatterBonusType (line 50)

## Name references

- None in leaveWinbackMode (line 16)
- showConfirmDialog in leaveWinbackMode (line 17)
- WinbackLeaveModeDialogView in leaveWinbackMode (line 18)
- WinbackTurnOffBattlesProcessor in leaveWinbackMode (line 19)
- reason in leaveWinbackMode (line 19)
- confirmDialog in leaveWinbackMode (line 19)
- result in leaveWinbackMode (line 20)
- callback in leaveWinbackMode (line 20)
- None in leaveWinbackMode (line 20)
- callback in leaveWinbackMode (line 21)
- g_prbLoader in selectRandom (line 28)
- prbDispatcher in selectRandom (line 29)
- None in selectRandom (line 29)
- prbDispatcher in selectRandom (line 30)
- PrbAction in selectRandom (line 30)
- PREBATTLE_ACTION_NAME in selectRandom (line 30)
- g_eventBus in selectRandom (line 31)
- events in selectRandom (line 31)
- R in selectRandom (line 31)
- AccountSettings in getWinbackSetting (line 36)
- Winback in getWinbackSetting (line 36)
- settingName in getWinbackSetting (line 36)
- AccountSettings in setWinbackSetting (line 40)
- Winback in setWinbackSetting (line 40)
- settings in setWinbackSetting (line 41)
- settingName in setWinbackSetting (line 41)
- settingValue in setWinbackSetting (line 41)
- AccountSettings in setWinbackSetting (line 42)
- Winback in setWinbackSetting (line 42)
- settings in setWinbackSetting (line 42)
- dependency in getQuestsFormatterBonusType (line 47)
- IWinbackController in getQuestsFormatterBonusType (line 47)
- winbackController in getQuestsFormatterBonusType (line 48)
- ARENA_BONUS_TYPE in getQuestsFormatterBonusType (line 49)
- ARENA_BONUS_TYPE in getQuestsFormatterBonusType (line 50)
