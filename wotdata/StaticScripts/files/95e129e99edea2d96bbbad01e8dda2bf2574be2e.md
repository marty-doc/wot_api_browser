# Static script analysis

- Source: scripts/client/comp7/gui/impl/lobby/tooltips/wins_indicator_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 64e25b6ed96e631ea390f1eb2b14c055e57b41a8
- Status: **SOURCE_PARSED**
- Module: wins_indicator_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WinsIndicatorTooltip — class (line 8)
  - Bases: ViewImpl
- WinsIndicatorTooltip.__slots__ — assignment (line 9)
- WinsIndicatorTooltip.__init__ — method (line 11)
  - Arguments: self; layoutID; params
  - Defaults: Call(func=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Name(id='R', ctx=Load()), attr='views', ctx=Load()), attr='comp7', ctx=Load()), attr='mono', ctx=Load()), attr='lobby', ctx=Load()), attr='tooltips', ctx=Load()), attr='wins_indicator_tooltip', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None); Name(id='None', ctx=Load())
- WinsIndicatorTooltip.__init__.settings — assignment (line 12)
- WinsIndicatorTooltip.viewModel — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- WinsIndicatorTooltip._onLoading — method (line 21)
  - Arguments: self

## Imports and inheritance

- wins_indicator_tooltip -> __future__ (IMPORTS, line 2)
- wins_indicator_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.tooltips.wins_indicator_tooltip_model (IMPORTS, line 3)
- wins_indicator_tooltip -> frameworks.wulf (IMPORTS, line 4)
- wins_indicator_tooltip -> gui.impl.gen (IMPORTS, line 5)
- wins_indicator_tooltip -> gui.impl.pub (IMPORTS, line 6)
- wins_indicator_tooltip.WinsIndicatorTooltip -> ViewImpl (INHERITS, line 8)

## Function and method calls

- WinsIndicatorTooltip.__init__ -> ViewSettings (line 12)
- WinsIndicatorTooltip.__init__ -> WinsIndicatorTooltipModel (line 13)
- WinsIndicatorTooltip.__init__ -> super().__init__ (line 14)
- WinsIndicatorTooltip.__init__ -> super (line 14)
- WinsIndicatorTooltip.viewModel -> super().getViewModel (line 19)
- WinsIndicatorTooltip.viewModel -> super (line 19)
- WinsIndicatorTooltip._onLoading -> super()._onLoading (line 22)
- WinsIndicatorTooltip._onLoading -> super (line 22)
- WinsIndicatorTooltip._onLoading -> self.viewModel.transaction (line 23)
- WinsIndicatorTooltip._onLoading -> vm.setStatisticsMode (line 24)
- WinsIndicatorTooltip._onLoading -> vm.setWinRate (line 25)
- WinsIndicatorTooltip._onLoading -> vm.setWinsCount (line 26)
- WinsIndicatorTooltip._onLoading -> vm.setLossCount (line 27)
- WinsIndicatorTooltip._onLoading -> vm.setDrawCount (line 28)

## Attribute access

- settings.model [STORE] (line 13)
- super().__init__ [LOAD] (line 14)
- self.__params [STORE] (line 15)
- super().getViewModel [LOAD] (line 19)
- super()._onLoading [LOAD] (line 22)
- self.viewModel.transaction [LOAD] (line 23)
- self.viewModel [LOAD] (line 23)
- vm.setStatisticsMode [LOAD] (line 24)
- self.__params [LOAD] (line 24)
- vm.setWinRate [LOAD] (line 25)
- self.__params [LOAD] (line 25)
- vm.setWinsCount [LOAD] (line 26)
- self.__params [LOAD] (line 26)
- vm.setLossCount [LOAD] (line 27)
- self.__params [LOAD] (line 27)
- vm.setDrawCount [LOAD] (line 28)
- self.__params [LOAD] (line 28)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in WinsIndicatorTooltip.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in WinsIndicatorTooltip.__init__ (line 15)
- RETURN in WinsIndicatorTooltip.viewModel (line 19)
- WITH in WinsIndicatorTooltip._onLoading (line 23)

## Name references

- ViewSettings in WinsIndicatorTooltip.__init__ (line 12)
- layoutID in WinsIndicatorTooltip.__init__ (line 12)
- settings in WinsIndicatorTooltip.__init__ (line 13)
- WinsIndicatorTooltipModel in WinsIndicatorTooltip.__init__ (line 13)
- super in WinsIndicatorTooltip.__init__ (line 14)
- WinsIndicatorTooltip in WinsIndicatorTooltip.__init__ (line 14)
- self in WinsIndicatorTooltip.__init__ (line 14)
- settings in WinsIndicatorTooltip.__init__ (line 14)
- self in WinsIndicatorTooltip.__init__ (line 15)
- params in WinsIndicatorTooltip.__init__ (line 15)
- super in WinsIndicatorTooltip.viewModel (line 19)
- WinsIndicatorTooltip in WinsIndicatorTooltip.viewModel (line 19)
- self in WinsIndicatorTooltip.viewModel (line 19)
- super in WinsIndicatorTooltip._onLoading (line 22)
- WinsIndicatorTooltip in WinsIndicatorTooltip._onLoading (line 22)
- self in WinsIndicatorTooltip._onLoading (line 22)
- self in WinsIndicatorTooltip._onLoading (line 23)
- vm in WinsIndicatorTooltip._onLoading (line 24)
- self in WinsIndicatorTooltip._onLoading (line 24)
- vm in WinsIndicatorTooltip._onLoading (line 25)
- self in WinsIndicatorTooltip._onLoading (line 25)
- vm in WinsIndicatorTooltip._onLoading (line 26)
- self in WinsIndicatorTooltip._onLoading (line 26)
- vm in WinsIndicatorTooltip._onLoading (line 27)
- self in WinsIndicatorTooltip._onLoading (line 27)
- vm in WinsIndicatorTooltip._onLoading (line 28)
- self in WinsIndicatorTooltip._onLoading (line 28)
