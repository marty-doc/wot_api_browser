# Static script analysis

- Source: scripts/client/gui/impl/lobby/personal_missions_30/tooltips/mission_progress_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 6426db5f3922d84cab36914d6627e38f49d8d042
- Status: **SOURCE_PARSED**
- Module: mission_progress_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MissionProgressTooltip — class (line 16)
  - Bases: ViewImpl
- MissionProgressTooltip.__itemsCache — assignment (line 17)
- MissionProgressTooltip.__init__ — method (line 19)
  - Arguments: self; mission; isCompleted
- MissionProgressTooltip.__init__.settings — assignment (line 20)
- MissionProgressTooltip.viewModel — property (line 25)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- MissionProgressTooltip._onLoading — method (line 29)
  - Arguments: self
- MissionProgressTooltip._onLoading.questConfig — assignment (line 31)
- MissionProgressTooltip._onLoading.totalMissionsAmount — assignment (line 32)
- MissionProgressTooltip._onLoading.battlesUniqueVehicles — assignment (line 34)
- MissionProgressTooltip._onLoading.vehicleNames — assignment (line 36)

## Imports and inheritance

- mission_progress_tooltip -> __future__ (IMPORTS, line 2)
- mission_progress_tooltip -> typing (IMPORTS, line 3)
- mission_progress_tooltip -> frameworks.wulf (IMPORTS, line 4)
- mission_progress_tooltip -> frameworks.wulf.view.array (IMPORTS, line 5)
- mission_progress_tooltip -> gui.impl.gen (IMPORTS, line 6)
- mission_progress_tooltip -> gui.impl.gen.view_models.views.lobby.personal_missions_30.tooltips.mission_progress_tooltip_model (IMPORTS, line 7)
- mission_progress_tooltip -> gui.impl.lobby.personal_missions_30.views_helpers (IMPORTS, line 8)
- mission_progress_tooltip -> gui.impl.pub (IMPORTS, line 9)
- mission_progress_tooltip -> helpers (IMPORTS, line 10)
- mission_progress_tooltip -> skeletons.gui.shared (IMPORTS, line 11)
- mission_progress_tooltip -> gui.impl.lobby.personal_missions_30.views_helpers (IMPORTS, line 13)
- mission_progress_tooltip -> gui.server_events.event_items (IMPORTS, line 14)
- mission_progress_tooltip.MissionProgressTooltip -> ViewImpl (INHERITS, line 16)

## Function and method calls

- MissionProgressTooltip -> dependency.descriptor (line 17)
- MissionProgressTooltip.__init__ -> ViewSettings (line 20)
- MissionProgressTooltip.__init__ -> R.views.mono.personal_missions_30.tooltips.mission_progress_tooltip (line 20)
- MissionProgressTooltip.__init__ -> MissionProgressTooltipModel (line 20)
- MissionProgressTooltip.__init__ -> super().__init__ (line 21)
- MissionProgressTooltip.__init__ -> super (line 21)
- MissionProgressTooltip.viewModel -> super().getViewModel (line 27)
- MissionProgressTooltip.viewModel -> super (line 27)
- MissionProgressTooltip._onLoading -> self.viewModel.transaction (line 30)
- MissionProgressTooltip._onLoading -> getMissionConfigData (line 31)
- MissionProgressTooltip._onLoading -> tx.setTotalMissionsAmount (line 33)
- MissionProgressTooltip._onLoading -> sorted (line 34)
- MissionProgressTooltip._onLoading -> self.__mission.getConditionsProgress().get (line 34)
- MissionProgressTooltip._onLoading -> self.__mission.getConditionsProgress (line 34)
- MissionProgressTooltip._onLoading -> set (line 34)
- MissionProgressTooltip._onLoading -> tx.setCompletedMissionsAmount (line 35)
- MissionProgressTooltip._onLoading -> len (line 35)
- MissionProgressTooltip._onLoading -> self.__itemsCache.items.getItemByCD (line 36)
- MissionProgressTooltip._onLoading -> fillStringsArray (line 37)
- MissionProgressTooltip._onLoading -> tx.getVehicles (line 37)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 12)
- dependency.descriptor [LOAD] (line 17)
- R.views.mono.personal_missions_30.tooltips.mission_progress_tooltip [LOAD] (line 20)
- R.views.mono.personal_missions_30.tooltips [LOAD] (line 20)
- R.views.mono.personal_missions_30 [LOAD] (line 20)
- R.views.mono [LOAD] (line 20)
- R.views [LOAD] (line 20)
- super().__init__ [LOAD] (line 21)
- self.__mission [STORE] (line 22)
- self.__isCompleted [STORE] (line 23)
- super().getViewModel [LOAD] (line 27)
- self.viewModel.transaction [LOAD] (line 30)
- self.viewModel [LOAD] (line 30)
- self.__mission [LOAD] (line 31)
- questConfig.maxProgressValue [LOAD] (line 32)
- tx.setTotalMissionsAmount [LOAD] (line 33)
- self.__mission.getConditionsProgress().get [LOAD] (line 34)
- self.__mission.getConditionsProgress [LOAD] (line 34)
- self.__mission [LOAD] (line 34)
- tx.setCompletedMissionsAmount [LOAD] (line 35)
- self.__isCompleted [LOAD] (line 35)
- self.__itemsCache.items.getItemByCD().shortUserName [LOAD] (line 36)
- self.__itemsCache.items.getItemByCD [LOAD] (line 36)
- self.__itemsCache.items [LOAD] (line 36)
- self.__itemsCache [LOAD] (line 36)
- tx.getVehicles [LOAD] (line 37)

## Control flow and exception handling

- IF in mission_progress_tooltip (line 12)
- ATTRIBUTE_ASSIGNMENT in MissionProgressTooltip.__init__ (line 22)
- ATTRIBUTE_ASSIGNMENT in MissionProgressTooltip.__init__ (line 23)
- RETURN in MissionProgressTooltip.viewModel (line 27)
- WITH in MissionProgressTooltip._onLoading (line 30)

## Name references

- typing in mission_progress_tooltip (line 12)
- dependency in MissionProgressTooltip (line 17)
- IItemsCache in MissionProgressTooltip (line 17)
- ViewSettings in MissionProgressTooltip.__init__ (line 20)
- R in MissionProgressTooltip.__init__ (line 20)
- MissionProgressTooltipModel in MissionProgressTooltip.__init__ (line 20)
- super in MissionProgressTooltip.__init__ (line 21)
- MissionProgressTooltip in MissionProgressTooltip.__init__ (line 21)
- self in MissionProgressTooltip.__init__ (line 21)
- settings in MissionProgressTooltip.__init__ (line 21)
- self in MissionProgressTooltip.__init__ (line 22)
- mission in MissionProgressTooltip.__init__ (line 22)
- self in MissionProgressTooltip.__init__ (line 23)
- isCompleted in MissionProgressTooltip.__init__ (line 23)
- super in MissionProgressTooltip.viewModel (line 27)
- MissionProgressTooltip in MissionProgressTooltip.viewModel (line 27)
- self in MissionProgressTooltip.viewModel (line 27)
- self in MissionProgressTooltip._onLoading (line 30)
- getMissionConfigData in MissionProgressTooltip._onLoading (line 31)
- self in MissionProgressTooltip._onLoading (line 31)
- questConfig in MissionProgressTooltip._onLoading (line 32)
- tx in MissionProgressTooltip._onLoading (line 33)
- totalMissionsAmount in MissionProgressTooltip._onLoading (line 33)
- sorted in MissionProgressTooltip._onLoading (line 34)
- self in MissionProgressTooltip._onLoading (line 34)
- set in MissionProgressTooltip._onLoading (line 34)
- tx in MissionProgressTooltip._onLoading (line 35)
- self in MissionProgressTooltip._onLoading (line 35)
- totalMissionsAmount in MissionProgressTooltip._onLoading (line 35)
- len in MissionProgressTooltip._onLoading (line 35)
- battlesUniqueVehicles in MissionProgressTooltip._onLoading (line 35)
- self in MissionProgressTooltip._onLoading (line 36)
- vehCD in MissionProgressTooltip._onLoading (line 36)
- battlesUniqueVehicles in MissionProgressTooltip._onLoading (line 36)
- fillStringsArray in MissionProgressTooltip._onLoading (line 37)
- vehicleNames in MissionProgressTooltip._onLoading (line 37)
- tx in MissionProgressTooltip._onLoading (line 37)
