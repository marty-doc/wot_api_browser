# Static script analysis

- Source: scripts/client/gui/impl/lobby/crew/tooltips/quick_training_lostxp_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 7fbbf1da8033a7ccc91fb0b0d453976f50f197cc
- Status: **SOURCE_PARSED**
- Module: quick_training_lostxp_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- QuickTrainingLostXpTooltip — class (line 6)
  - Bases: ViewImpl
- QuickTrainingLostXpTooltip.__init__ — method (line 8)
  - Arguments: self
- QuickTrainingLostXpTooltip.__init__.settings — assignment (line 9)
- QuickTrainingLostXpTooltip.viewModel — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())

## Imports and inheritance

- quick_training_lostxp_tooltip -> frameworks.wulf (IMPORTS, line 2)
- quick_training_lostxp_tooltip -> gui.impl.gen (IMPORTS, line 3)
- quick_training_lostxp_tooltip -> gui.impl.pub (IMPORTS, line 4)
- quick_training_lostxp_tooltip.QuickTrainingLostXpTooltip -> ViewImpl (INHERITS, line 6)

## Function and method calls

- QuickTrainingLostXpTooltip.__init__ -> ViewSettings (line 9)
- QuickTrainingLostXpTooltip.__init__ -> R.views.lobby.crew.tooltips.QuickTrainingLostXpTooltip (line 9)
- QuickTrainingLostXpTooltip.__init__ -> ViewModel (line 9)
- QuickTrainingLostXpTooltip.__init__ -> super().__init__ (line 10)
- QuickTrainingLostXpTooltip.__init__ -> super (line 10)
- QuickTrainingLostXpTooltip.viewModel -> super().getViewModel (line 14)
- QuickTrainingLostXpTooltip.viewModel -> super (line 14)

## Attribute access

- R.views.lobby.crew.tooltips.QuickTrainingLostXpTooltip [LOAD] (line 9)
- R.views.lobby.crew.tooltips [LOAD] (line 9)
- R.views.lobby.crew [LOAD] (line 9)
- R.views.lobby [LOAD] (line 9)
- R.views [LOAD] (line 9)
- super().__init__ [LOAD] (line 10)
- super().getViewModel [LOAD] (line 14)

## Control flow and exception handling

- RETURN in QuickTrainingLostXpTooltip.viewModel (line 14)

## Name references

- ViewSettings in QuickTrainingLostXpTooltip.__init__ (line 9)
- R in QuickTrainingLostXpTooltip.__init__ (line 9)
- ViewModel in QuickTrainingLostXpTooltip.__init__ (line 9)
- super in QuickTrainingLostXpTooltip.__init__ (line 10)
- QuickTrainingLostXpTooltip in QuickTrainingLostXpTooltip.__init__ (line 10)
- self in QuickTrainingLostXpTooltip.__init__ (line 10)
- settings in QuickTrainingLostXpTooltip.__init__ (line 10)
- super in QuickTrainingLostXpTooltip.viewModel (line 14)
- QuickTrainingLostXpTooltip in QuickTrainingLostXpTooltip.viewModel (line 14)
- self in QuickTrainingLostXpTooltip.viewModel (line 14)
