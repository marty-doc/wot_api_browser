# Static script analysis

- Source: scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_entry_point_tooltip_view.py
- Source type: loose
- Package: 
- SHA-1: e1513723f449ca67d890244f3a483b5df52f169d
- Status: **SOURCE_PARSED**
- Module: fun_random_entry_point_tooltip_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FunRandomEntryPointTooltipView — class (line 12)
  - Bases: ViewImpl; FunAssetPacksMixin; FunSubModesWatcher
- FunRandomEntryPointTooltipView.__init__ — method (line 14)
  - Arguments: self
- FunRandomEntryPointTooltipView.__init__.settings — assignment (line 15)
- FunRandomEntryPointTooltipView.viewModel — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- FunRandomEntryPointTooltipView._onLoading — method (line 22)
  - Arguments: self
- FunRandomEntryPointTooltipView._onLoading.status — assignment (line 24)
- FunRandomEntryPointTooltipView._onLoading.endTime — assignment (line 27)
- FunRandomEntryPointTooltipView._onLoading.leftTime — assignment (line 28)

## Imports and inheritance

- fun_random_entry_point_tooltip_view -> __future__ (IMPORTS, line 2)
- fun_random_entry_point_tooltip_view -> frameworks.wulf (IMPORTS, line 3)
- fun_random_entry_point_tooltip_view -> fun_random.gui.feature.fun_constants (IMPORTS, line 4)
- fun_random_entry_point_tooltip_view -> fun_random.gui.feature.util.fun_mixins (IMPORTS, line 5)
- fun_random_entry_point_tooltip_view -> fun_random.gui.impl.gen.view_models.views.lobby.tooltips.fun_random_entry_point_tooltip_view_model (IMPORTS, line 6)
- fun_random_entry_point_tooltip_view -> fun_random.gui.impl.lobby.common.fun_view_helpers (IMPORTS, line 7)
- fun_random_entry_point_tooltip_view -> gui.impl.pub (IMPORTS, line 8)
- fun_random_entry_point_tooltip_view -> gui.impl.gen (IMPORTS, line 9)
- fun_random_entry_point_tooltip_view -> helpers (IMPORTS, line 10)
- fun_random_entry_point_tooltip_view.FunRandomEntryPointTooltipView -> ViewImpl (INHERITS, line 12)
- fun_random_entry_point_tooltip_view.FunRandomEntryPointTooltipView -> FunAssetPacksMixin (INHERITS, line 12)
- fun_random_entry_point_tooltip_view.FunRandomEntryPointTooltipView -> FunSubModesWatcher (INHERITS, line 12)

## Function and method calls

- FunRandomEntryPointTooltipView.__init__ -> ViewSettings (line 15)
- FunRandomEntryPointTooltipView.__init__ -> R.views.fun_random.mono.lobby.tooltips.entry_point_tooltip (line 15)
- FunRandomEntryPointTooltipView.__init__ -> FunRandomEntryPointTooltipViewModel (line 15)
- FunRandomEntryPointTooltipView.__init__ -> super().__init__ (line 16)
- FunRandomEntryPointTooltipView.__init__ -> super (line 16)
- FunRandomEntryPointTooltipView.viewModel -> super().getViewModel (line 20)
- FunRandomEntryPointTooltipView.viewModel -> super (line 20)
- FunRandomEntryPointTooltipView._onLoading -> self.viewModel.transaction (line 23)
- FunRandomEntryPointTooltipView._onLoading -> self.getSubModesStatus (line 24)
- FunRandomEntryPointTooltipView._onLoading -> model.setAssetsPointer (line 25)
- FunRandomEntryPointTooltipView._onLoading -> self.getModeAssetsPointer (line 25)
- FunRandomEntryPointTooltipView._onLoading -> model.setModeState (line 26)
- FunRandomEntryPointTooltipView._onLoading -> getFunRandomEventState (line 26)
- FunRandomEntryPointTooltipView._onLoading -> time_utils.getTimeDeltaFromNowInLocal (line 28)
- FunRandomEntryPointTooltipView._onLoading -> model.setStartTime (line 29)
- FunRandomEntryPointTooltipView._onLoading -> model.setLeftTime (line 30)
- FunRandomEntryPointTooltipView._onLoading -> model.setEndTime (line 31)
- FunRandomEntryPointTooltipView._onLoading -> packPerformanceAlertInfo (line 32)
- FunRandomEntryPointTooltipView._onLoading -> self._funRandomCtrl.subModesInfo.getPerformanceAlertGroup (line 32)

## Attribute access

- R.views.fun_random.mono.lobby.tooltips.entry_point_tooltip [LOAD] (line 15)
- R.views.fun_random.mono.lobby.tooltips [LOAD] (line 15)
- R.views.fun_random.mono.lobby [LOAD] (line 15)
- R.views.fun_random.mono [LOAD] (line 15)
- R.views.fun_random [LOAD] (line 15)
- R.views [LOAD] (line 15)
- super().__init__ [LOAD] (line 16)
- super().getViewModel [LOAD] (line 20)
- self.viewModel.transaction [LOAD] (line 23)
- self.viewModel [LOAD] (line 23)
- self.getSubModesStatus [LOAD] (line 24)
- model.setAssetsPointer [LOAD] (line 25)
- self.getModeAssetsPointer [LOAD] (line 25)
- model.setModeState [LOAD] (line 26)
- status.endTime [LOAD] (line 27)
- status.state [LOAD] (line 28)
- FunSubModesState.NOT_AVAILABLE [LOAD] (line 28)
- status.primeDelta [LOAD] (line 28)
- time_utils.getTimeDeltaFromNowInLocal [LOAD] (line 28)
- model.setStartTime [LOAD] (line 29)
- status.rightBorder [LOAD] (line 29)
- model.setLeftTime [LOAD] (line 30)
- model.setEndTime [LOAD] (line 31)
- model.performance [LOAD] (line 32)
- self._funRandomCtrl.subModesInfo.getPerformanceAlertGroup [LOAD] (line 32)
- self._funRandomCtrl.subModesInfo [LOAD] (line 32)
- self._funRandomCtrl [LOAD] (line 32)

## Control flow and exception handling

- RETURN in FunRandomEntryPointTooltipView.viewModel (line 20)
- WITH in FunRandomEntryPointTooltipView._onLoading (line 23)

## Name references

- ViewSettings in FunRandomEntryPointTooltipView.__init__ (line 15)
- R in FunRandomEntryPointTooltipView.__init__ (line 15)
- FunRandomEntryPointTooltipViewModel in FunRandomEntryPointTooltipView.__init__ (line 15)
- super in FunRandomEntryPointTooltipView.__init__ (line 16)
- FunRandomEntryPointTooltipView in FunRandomEntryPointTooltipView.__init__ (line 16)
- self in FunRandomEntryPointTooltipView.__init__ (line 16)
- settings in FunRandomEntryPointTooltipView.__init__ (line 16)
- super in FunRandomEntryPointTooltipView.viewModel (line 20)
- FunRandomEntryPointTooltipView in FunRandomEntryPointTooltipView.viewModel (line 20)
- self in FunRandomEntryPointTooltipView.viewModel (line 20)
- self in FunRandomEntryPointTooltipView._onLoading (line 23)
- self in FunRandomEntryPointTooltipView._onLoading (line 24)
- model in FunRandomEntryPointTooltipView._onLoading (line 25)
- self in FunRandomEntryPointTooltipView._onLoading (line 25)
- model in FunRandomEntryPointTooltipView._onLoading (line 26)
- getFunRandomEventState in FunRandomEntryPointTooltipView._onLoading (line 26)
- status in FunRandomEntryPointTooltipView._onLoading (line 26)
- status in FunRandomEntryPointTooltipView._onLoading (line 27)
- status in FunRandomEntryPointTooltipView._onLoading (line 28)
- FunSubModesState in FunRandomEntryPointTooltipView._onLoading (line 28)
- status in FunRandomEntryPointTooltipView._onLoading (line 28)
- time_utils in FunRandomEntryPointTooltipView._onLoading (line 28)
- endTime in FunRandomEntryPointTooltipView._onLoading (line 28)
- model in FunRandomEntryPointTooltipView._onLoading (line 29)
- status in FunRandomEntryPointTooltipView._onLoading (line 29)
- model in FunRandomEntryPointTooltipView._onLoading (line 30)
- leftTime in FunRandomEntryPointTooltipView._onLoading (line 30)
- model in FunRandomEntryPointTooltipView._onLoading (line 31)
- endTime in FunRandomEntryPointTooltipView._onLoading (line 31)
- packPerformanceAlertInfo in FunRandomEntryPointTooltipView._onLoading (line 32)
- model in FunRandomEntryPointTooltipView._onLoading (line 32)
- self in FunRandomEntryPointTooltipView._onLoading (line 32)
