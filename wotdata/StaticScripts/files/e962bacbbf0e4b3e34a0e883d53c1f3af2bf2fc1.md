# Static script analysis

- Source: scripts/client/comp7/gui/impl/lobby/tooltips/last_update_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 49a6bb4912a9f36cc2e517a29b528c6172206f56
- Status: **SOURCE_PARSED**
- Module: last_update_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LastUpdateTooltip — class (line 10)
  - Bases: ViewImpl
- LastUpdateTooltip.__slots__ — assignment (line 11)
- LastUpdateTooltip.__comp7Controller — assignment (line 12)
- LastUpdateTooltip.__init__ — method (line 14)
  - Arguments: self
- LastUpdateTooltip.__init__.settings — assignment (line 15)
- LastUpdateTooltip.viewModel — property (line 21)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- LastUpdateTooltip._onLoading — method (line 25)
  - Arguments: self; description; updateTime
  - Defaults: Name(id='None', ctx=Load())

## Imports and inheritance

- last_update_tooltip -> __future__ (IMPORTS, line 2)
- last_update_tooltip -> frameworks.wulf (IMPORTS, line 3)
- last_update_tooltip -> gui.impl.gen (IMPORTS, line 4)
- last_update_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.tooltips.last_update_tooltip_model (IMPORTS, line 5)
- last_update_tooltip -> gui.impl.pub (IMPORTS, line 6)
- last_update_tooltip -> helpers (IMPORTS, line 7)
- last_update_tooltip -> skeletons.gui.game_control (IMPORTS, line 8)
- last_update_tooltip.LastUpdateTooltip -> ViewImpl (INHERITS, line 10)

## Function and method calls

- LastUpdateTooltip -> dependency.descriptor (line 12)
- LastUpdateTooltip.__init__ -> ViewSettings (line 15)
- LastUpdateTooltip.__init__ -> R.views.comp7.mono.lobby.tooltips.last_update_tooltip (line 15)
- LastUpdateTooltip.__init__ -> LastUpdateTooltipModel (line 16)
- LastUpdateTooltip.__init__ -> super().__init__ (line 19)
- LastUpdateTooltip.__init__ -> super (line 19)
- LastUpdateTooltip.viewModel -> super().getViewModel (line 23)
- LastUpdateTooltip.viewModel -> super (line 23)
- LastUpdateTooltip._onLoading -> super()._onLoading (line 26)
- LastUpdateTooltip._onLoading -> super (line 26)
- LastUpdateTooltip._onLoading -> self.viewModel.setDescription (line 27)
- LastUpdateTooltip._onLoading -> self.viewModel.setLeaderboardUpdateTimestamp (line 28)

## Attribute access

- dependency.descriptor [LOAD] (line 12)
- R.views.comp7.mono.lobby.tooltips.last_update_tooltip [LOAD] (line 15)
- R.views.comp7.mono.lobby.tooltips [LOAD] (line 15)
- R.views.comp7.mono.lobby [LOAD] (line 15)
- R.views.comp7.mono [LOAD] (line 15)
- R.views.comp7 [LOAD] (line 15)
- R.views [LOAD] (line 15)
- settings.model [STORE] (line 16)
- settings.args [STORE] (line 17)
- settings.kwargs [STORE] (line 18)
- super().__init__ [LOAD] (line 19)
- super().getViewModel [LOAD] (line 23)
- super()._onLoading [LOAD] (line 26)
- self.viewModel.setDescription [LOAD] (line 27)
- self.viewModel [LOAD] (line 27)
- self.viewModel.setLeaderboardUpdateTimestamp [LOAD] (line 28)
- self.viewModel [LOAD] (line 28)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in LastUpdateTooltip.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in LastUpdateTooltip.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in LastUpdateTooltip.__init__ (line 18)
- RETURN in LastUpdateTooltip.viewModel (line 23)

## Name references

- dependency in LastUpdateTooltip (line 12)
- IComp7Controller in LastUpdateTooltip (line 12)
- ViewSettings in LastUpdateTooltip.__init__ (line 15)
- R in LastUpdateTooltip.__init__ (line 15)
- settings in LastUpdateTooltip.__init__ (line 16)
- LastUpdateTooltipModel in LastUpdateTooltip.__init__ (line 16)
- settings in LastUpdateTooltip.__init__ (line 17)
- args in LastUpdateTooltip.__init__ (line 17)
- settings in LastUpdateTooltip.__init__ (line 18)
- kwargs in LastUpdateTooltip.__init__ (line 18)
- super in LastUpdateTooltip.__init__ (line 19)
- LastUpdateTooltip in LastUpdateTooltip.__init__ (line 19)
- self in LastUpdateTooltip.__init__ (line 19)
- settings in LastUpdateTooltip.__init__ (line 19)
- super in LastUpdateTooltip.viewModel (line 23)
- LastUpdateTooltip in LastUpdateTooltip.viewModel (line 23)
- self in LastUpdateTooltip.viewModel (line 23)
- super in LastUpdateTooltip._onLoading (line 26)
- LastUpdateTooltip in LastUpdateTooltip._onLoading (line 26)
- self in LastUpdateTooltip._onLoading (line 26)
- args in LastUpdateTooltip._onLoading (line 26)
- kwargs in LastUpdateTooltip._onLoading (line 26)
- self in LastUpdateTooltip._onLoading (line 27)
- description in LastUpdateTooltip._onLoading (line 27)
- self in LastUpdateTooltip._onLoading (line 28)
- updateTime in LastUpdateTooltip._onLoading (line 28)
