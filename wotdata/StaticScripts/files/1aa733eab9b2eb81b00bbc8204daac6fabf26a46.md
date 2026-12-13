# Static script analysis

- Source: scripts/client/last_stand/gui/impl/lobby/tooltips/event_banner_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 23b506aef95983426b939e999f7f8df484ea6e57
- Status: **SOURCE_PARSED**
- Module: event_banner_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PERFORMANCE_MAP — assignment (line 11)
- EventBannerTooltipView — class (line 15)
  - Bases: ViewImpl
- EventBannerTooltipView.lsCtrl — assignment (line 16)
- EventBannerTooltipView.__slots__ — assignment (line 17)
- EventBannerTooltipView.__init__ — method (line 19)
  - Arguments: self; layoutID
  - Defaults: Call(func=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Name(id='R', ctx=Load()), attr='views', ctx=Load()), attr='last_stand', ctx=Load()), attr='mono', ctx=Load()), attr='lobby', ctx=Load()), attr='tooltips', ctx=Load()), attr='banner_tooltip', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- EventBannerTooltipView.__init__.settings — assignment (line 20)
- EventBannerTooltipView.viewModel — property (line 24)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- EventBannerTooltipView._onLoading — method (line 28)
  - Arguments: self

## Imports and inheritance

- event_banner_tooltip -> __future__ (IMPORTS, line 2)
- event_banner_tooltip -> frameworks.wulf (IMPORTS, line 3)
- event_banner_tooltip -> gui.impl.gen (IMPORTS, line 4)
- event_banner_tooltip -> gui.impl.gen.view_models.views.lobby.common.mode_performance_model (IMPORTS, line 5)
- event_banner_tooltip -> gui.impl.pub (IMPORTS, line 6)
- event_banner_tooltip -> helpers (IMPORTS, line 7)
- event_banner_tooltip -> last_stand.gui.impl.gen.view_models.views.lobby.event_banner_view_model (IMPORTS, line 8)
- event_banner_tooltip -> last_stand.gui.shared.utils.performance_analyzer (IMPORTS, line 9)
- event_banner_tooltip -> last_stand.skeletons.ls_controller (IMPORTS, line 10)
- event_banner_tooltip.EventBannerTooltipView -> ViewImpl (INHERITS, line 15)

## Function and method calls

- EventBannerTooltipView -> dependency.descriptor (line 16)
- EventBannerTooltipView.__init__ -> ViewSettings (line 20)
- EventBannerTooltipView.__init__ -> EventBannerViewModel (line 21)
- EventBannerTooltipView.__init__ -> super().__init__ (line 22)
- EventBannerTooltipView.__init__ -> super (line 22)
- EventBannerTooltipView.viewModel -> super().getViewModel (line 26)
- EventBannerTooltipView.viewModel -> super (line 26)
- EventBannerTooltipView._onLoading -> super()._onLoading (line 29)
- EventBannerTooltipView._onLoading -> super (line 29)
- EventBannerTooltipView._onLoading -> self.getViewModel().transaction (line 30)
- EventBannerTooltipView._onLoading -> self.getViewModel (line 30)
- EventBannerTooltipView._onLoading -> model.setPerformanceRisk (line 31)
- EventBannerTooltipView._onLoading -> PERFORMANCE_MAP.get (line 31)
- EventBannerTooltipView._onLoading -> self.lsCtrl.getPerformanceGroup (line 31)
- EventBannerTooltipView._onLoading -> model.setDate (line 32)
- EventBannerTooltipView._onLoading -> time_utils.getServerUTCTime (line 32)
- EventBannerTooltipView._onLoading -> model.setEndDate (line 33)
- EventBannerTooltipView._onLoading -> self.lsCtrl.getModeSettings (line 33)

## Attribute access

- PerformanceGroup.LOW_RISK [LOAD] (line 11)
- PerformanceGroup.MEDIUM_RISK [LOAD] (line 12)
- PerformanceGroup.HIGH_RISK [LOAD] (line 13)
- PerformanceRiskEnum.LOWRISK [LOAD] (line 11)
- PerformanceRiskEnum.MEDIUMRISK [LOAD] (line 12)
- PerformanceRiskEnum.HIGHRISK [LOAD] (line 13)
- dependency.descriptor [LOAD] (line 16)
- settings.model [STORE] (line 21)
- super().__init__ [LOAD] (line 22)
- super().getViewModel [LOAD] (line 26)
- super()._onLoading [LOAD] (line 29)
- self.getViewModel().transaction [LOAD] (line 30)
- self.getViewModel [LOAD] (line 30)
- model.setPerformanceRisk [LOAD] (line 31)
- PERFORMANCE_MAP.get [LOAD] (line 31)
- self.lsCtrl.getPerformanceGroup [LOAD] (line 31)
- self.lsCtrl [LOAD] (line 31)
- PerformanceRiskEnum.LOWRISK [LOAD] (line 31)
- model.setDate [LOAD] (line 32)
- time_utils.getServerUTCTime [LOAD] (line 32)
- model.setEndDate [LOAD] (line 33)
- self.lsCtrl.getModeSettings().endDate [LOAD] (line 33)
- self.lsCtrl.getModeSettings [LOAD] (line 33)
- self.lsCtrl [LOAD] (line 33)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in EventBannerTooltipView.__init__ (line 21)
- RETURN in EventBannerTooltipView.viewModel (line 26)
- WITH in EventBannerTooltipView._onLoading (line 30)

## Name references

- PerformanceGroup in event_banner_tooltip (line 11)
- PerformanceGroup in event_banner_tooltip (line 12)
- PerformanceGroup in event_banner_tooltip (line 13)
- PerformanceRiskEnum in event_banner_tooltip (line 11)
- PerformanceRiskEnum in event_banner_tooltip (line 12)
- PerformanceRiskEnum in event_banner_tooltip (line 13)
- dependency in EventBannerTooltipView (line 16)
- ILSController in EventBannerTooltipView (line 16)
- ViewSettings in EventBannerTooltipView.__init__ (line 20)
- layoutID in EventBannerTooltipView.__init__ (line 20)
- settings in EventBannerTooltipView.__init__ (line 21)
- EventBannerViewModel in EventBannerTooltipView.__init__ (line 21)
- super in EventBannerTooltipView.__init__ (line 22)
- EventBannerTooltipView in EventBannerTooltipView.__init__ (line 22)
- self in EventBannerTooltipView.__init__ (line 22)
- settings in EventBannerTooltipView.__init__ (line 22)
- super in EventBannerTooltipView.viewModel (line 26)
- EventBannerTooltipView in EventBannerTooltipView.viewModel (line 26)
- self in EventBannerTooltipView.viewModel (line 26)
- super in EventBannerTooltipView._onLoading (line 29)
- EventBannerTooltipView in EventBannerTooltipView._onLoading (line 29)
- self in EventBannerTooltipView._onLoading (line 29)
- args in EventBannerTooltipView._onLoading (line 29)
- kwargs in EventBannerTooltipView._onLoading (line 29)
- self in EventBannerTooltipView._onLoading (line 30)
- model in EventBannerTooltipView._onLoading (line 31)
- PERFORMANCE_MAP in EventBannerTooltipView._onLoading (line 31)
- self in EventBannerTooltipView._onLoading (line 31)
- PerformanceRiskEnum in EventBannerTooltipView._onLoading (line 31)
- model in EventBannerTooltipView._onLoading (line 32)
- time_utils in EventBannerTooltipView._onLoading (line 32)
- model in EventBannerTooltipView._onLoading (line 33)
- self in EventBannerTooltipView._onLoading (line 33)
