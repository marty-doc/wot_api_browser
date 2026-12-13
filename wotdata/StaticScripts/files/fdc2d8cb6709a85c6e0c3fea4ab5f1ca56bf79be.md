# Static script analysis

- Source: scripts/client/grinch/gui/Scaleform/daapi/view/battle/settings_window.pyc
- Source type: loose
- Package: 
- SHA-1: 53f31506fb2cf71efa3c5597811065b060c28ac4
- Status: **BYTECODE_DECOMPILED**
- Module: settings_window

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GrinchSettingsWindow — class (line 11)
  - Bases: SettingsWindow
- GrinchSettingsWindow.__sessionProvider — assignment (line 12)
- GrinchSettingsWindow._TAB_NAME_TO_INDEX — assignment (line 13)
- GrinchSettingsWindow.__init__ — method (line 21)
  - Arguments: self
- GrinchSettingsWindow.as_setCountersDataS — method (line 26)
  - Arguments: self; countersData
- GrinchSettingsWindow.as_setCountersDataS.disabledTabs — assignment (line 27)
- GrinchSettingsWindow.as_setCountersDataS.countersData — assignment (line 28)
- GrinchSettingsWindow._populate — method (line 31)
  - Arguments: self

## Imports and inheritance

- settings_window -> __future__ (IMPORTS, line 2)
- settings_window -> account_helpers.settings_core.settings_constants (IMPORTS, line 3)
- settings_window -> gui.Scaleform.daapi.view.common.settings (IMPORTS, line 4)
- settings_window -> gui.impl (IMPORTS, line 5)
- settings_window -> gui.impl.gen (IMPORTS, line 6)
- settings_window -> gui.shared.event_dispatcher (IMPORTS, line 7)
- settings_window -> helpers (IMPORTS, line 8)
- settings_window -> skeletons.gui.battle_session (IMPORTS, line 9)
- settings_window.GrinchSettingsWindow -> SettingsWindow (INHERITS, line 11)

## Function and method calls

- GrinchSettingsWindow -> dependency.descriptor (line 12)
- GrinchSettingsWindow.__init__ -> super().__init__ (line 22)
- GrinchSettingsWindow.__init__ -> super (line 22)
- GrinchSettingsWindow.as_setCountersDataS -> super().as_setCountersDataS (line 29)
- GrinchSettingsWindow.as_setCountersDataS -> super (line 29)
- GrinchSettingsWindow._populate -> super()._populate (line 32)
- GrinchSettingsWindow._populate -> super (line 32)
- GrinchSettingsWindow._populate -> self.as_setDisabledTabsOverlayS (line 33)
- GrinchSettingsWindow._populate -> backport.text (line 33)
- GrinchSettingsWindow._populate -> R.strings.grinch.battle.settings.disabled (line 33)

## Attribute access

- dependency.descriptor [LOAD] (line 12)
- SETTINGS_GROUP.GAME_SETTINGS [LOAD] (line 13)
- SETTINGS_GROUP.GRAPHICS_SETTINGS [LOAD] (line 14)
- SETTINGS_GROUP.SOUND_SETTINGS [LOAD] (line 15)
- SETTINGS_GROUP.CONTROLS_SETTINGS [LOAD] (line 16)
- SETTINGS_GROUP.AIM_SETTINGS [LOAD] (line 17)
- SETTINGS_GROUP.MARKERS_SETTINGS [LOAD] (line 18)
- SETTINGS_GROUP.FEEDBACK_SETTINGS [LOAD] (line 19)
- SettingsTabIndex.GAME [LOAD] (line 13)
- SettingsTabIndex.GRAPHICS [LOAD] (line 14)
- SettingsTabIndex.SOUND [LOAD] (line 15)
- SettingsTabIndex.CONTROL [LOAD] (line 16)
- SettingsTabIndex.AIM [LOAD] (line 17)
- SettingsTabIndex.MARKERS [LOAD] (line 18)
- SettingsTabIndex.FEEDBACK [LOAD] (line 19)
- super().__init__ [LOAD] (line 22)
- self.__sessionProvider.dynamic.overrideSettingsController.defaultTab [LOAD] (line 24)
- self.__sessionProvider.dynamic.overrideSettingsController [LOAD] (line 24)
- self.__sessionProvider.dynamic [LOAD] (line 24)
- self.__sessionProvider [LOAD] (line 24)
- self.__sessionProvider.dynamic.overrideSettingsController.disabledTabs [LOAD] (line 27)
- self.__sessionProvider.dynamic.overrideSettingsController [LOAD] (line 27)
- self.__sessionProvider.dynamic [LOAD] (line 27)
- self.__sessionProvider [LOAD] (line 27)
- self._TAB_NAME_TO_INDEX [LOAD] (line 28)
- super().as_setCountersDataS [LOAD] (line 29)
- super()._populate [LOAD] (line 32)
- self.as_setDisabledTabsOverlayS [LOAD] (line 33)
- self.__sessionProvider.dynamic.overrideSettingsController.disabledTabs [LOAD] (line 33)
- self.__sessionProvider.dynamic.overrideSettingsController [LOAD] (line 33)
- self.__sessionProvider.dynamic [LOAD] (line 33)
- self.__sessionProvider [LOAD] (line 33)
- backport.text [LOAD] (line 33)
- R.strings.grinch.battle.settings.disabled [LOAD] (line 33)
- R.strings.grinch.battle.settings [LOAD] (line 33)
- R.strings.grinch.battle [LOAD] (line 33)
- R.strings.grinch [LOAD] (line 33)
- R.strings [LOAD] (line 33)

## Control flow and exception handling


## Name references

- dependency in GrinchSettingsWindow (line 12)
- IBattleSessionProvider in GrinchSettingsWindow (line 12)
- SETTINGS_GROUP in GrinchSettingsWindow (line 13)
- SETTINGS_GROUP in GrinchSettingsWindow (line 14)
- SETTINGS_GROUP in GrinchSettingsWindow (line 15)
- SETTINGS_GROUP in GrinchSettingsWindow (line 16)
- SETTINGS_GROUP in GrinchSettingsWindow (line 17)
- SETTINGS_GROUP in GrinchSettingsWindow (line 18)
- SETTINGS_GROUP in GrinchSettingsWindow (line 19)
- SettingsTabIndex in GrinchSettingsWindow (line 13)
- SettingsTabIndex in GrinchSettingsWindow (line 14)
- SettingsTabIndex in GrinchSettingsWindow (line 15)
- SettingsTabIndex in GrinchSettingsWindow (line 16)
- SettingsTabIndex in GrinchSettingsWindow (line 17)
- SettingsTabIndex in GrinchSettingsWindow (line 18)
- SettingsTabIndex in GrinchSettingsWindow (line 19)
- super in GrinchSettingsWindow.__init__ (line 22)
- GrinchSettingsWindow in GrinchSettingsWindow.__init__ (line 22)
- self in GrinchSettingsWindow.__init__ (line 22)
- True in GrinchSettingsWindow.__init__ (line 22)
- True in GrinchSettingsWindow.__init__ (line 23)
- self in GrinchSettingsWindow.__init__ (line 24)
- self in GrinchSettingsWindow.as_setCountersDataS (line 27)
- item in GrinchSettingsWindow.as_setCountersDataS (line 28)
- countersData in GrinchSettingsWindow.as_setCountersDataS (line 28)
- self in GrinchSettingsWindow.as_setCountersDataS (line 28)
- item in GrinchSettingsWindow.as_setCountersDataS (line 28)
- disabledTabs in GrinchSettingsWindow.as_setCountersDataS (line 28)
- super in GrinchSettingsWindow.as_setCountersDataS (line 29)
- GrinchSettingsWindow in GrinchSettingsWindow.as_setCountersDataS (line 29)
- self in GrinchSettingsWindow.as_setCountersDataS (line 29)
- countersData in GrinchSettingsWindow.as_setCountersDataS (line 29)
- super in GrinchSettingsWindow._populate (line 32)
- GrinchSettingsWindow in GrinchSettingsWindow._populate (line 32)
- self in GrinchSettingsWindow._populate (line 32)
- self in GrinchSettingsWindow._populate (line 33)
- self in GrinchSettingsWindow._populate (line 33)
- backport in GrinchSettingsWindow._populate (line 33)
- R in GrinchSettingsWindow._populate (line 33)
