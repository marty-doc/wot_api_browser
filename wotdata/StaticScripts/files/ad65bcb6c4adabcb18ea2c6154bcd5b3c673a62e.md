# Static script analysis

- Source: scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: c20fbae52204beeed3a6ce18dbbc5ccc69dfe35d
- Status: **BYTECODE_DECOMPILED**
- Module: entry_point_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7EntryPointTooltip — class (line 12)
  - Bases: Comp7CoreEntryPointTooltip
- Comp7EntryPointTooltip.__comp7Controller — assignment (line 13)
- Comp7EntryPointTooltip.__init__ — method (line 15)
  - Arguments: self; eventBanner
- Comp7EntryPointTooltip.__init__.settings — assignment (line 16)
- Comp7EntryPointTooltip._modeController — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7EntryPointTooltip._seasonStateClazz — property (line 24)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7EntryPointTooltip._seasonNameClazz — property (line 28)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7EntryPointTooltip._getEvents — method (line 32)
  - Arguments: self
- Comp7EntryPointTooltip.__onConfigChanged — method (line 35)
  - Arguments: self

## Imports and inheritance

- entry_point_tooltip -> __future__ (IMPORTS, line 2)
- entry_point_tooltip -> comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip (IMPORTS, line 3)
- entry_point_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.enums (IMPORTS, line 4)
- entry_point_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.season_model (IMPORTS, line 5)
- entry_point_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.tooltips.entry_point_tooltip_model (IMPORTS, line 6)
- entry_point_tooltip -> frameworks.wulf (IMPORTS, line 7)
- entry_point_tooltip -> gui.impl.gen (IMPORTS, line 8)
- entry_point_tooltip -> helpers (IMPORTS, line 9)
- entry_point_tooltip -> skeletons.gui.game_control (IMPORTS, line 10)
- entry_point_tooltip.Comp7EntryPointTooltip -> Comp7CoreEntryPointTooltip (INHERITS, line 12)

## Function and method calls

- Comp7EntryPointTooltip -> dependency.descriptor (line 13)
- Comp7EntryPointTooltip.__init__ -> ViewSettings (line 16)
- Comp7EntryPointTooltip.__init__ -> R.views.comp7.mono.lobby.tooltips.entry_point_tooltip (line 16)
- Comp7EntryPointTooltip.__init__ -> EntryPointTooltipModel (line 17)
- Comp7EntryPointTooltip.__init__ -> super().__init__ (line 18)
- Comp7EntryPointTooltip.__init__ -> super (line 18)
- Comp7EntryPointTooltip._getEvents -> super()._getEvents (line 33)
- Comp7EntryPointTooltip._getEvents -> super (line 33)
- Comp7EntryPointTooltip.__onConfigChanged -> self._updateState (line 36)

## Attribute access

- dependency.descriptor [LOAD] (line 13)
- R.views.comp7.mono.lobby.tooltips.entry_point_tooltip [LOAD] (line 16)
- R.views.comp7.mono.lobby.tooltips [LOAD] (line 16)
- R.views.comp7.mono.lobby [LOAD] (line 16)
- R.views.comp7.mono [LOAD] (line 16)
- R.views.comp7 [LOAD] (line 16)
- R.views [LOAD] (line 16)
- settings.model [STORE] (line 17)
- super().__init__ [LOAD] (line 18)
- self.__comp7Controller [LOAD] (line 22)
- super()._getEvents [LOAD] (line 33)
- self.__comp7Controller.onComp7RanksConfigChanged [LOAD] (line 33)
- self.__comp7Controller [LOAD] (line 33)
- self.__onConfigChanged [LOAD] (line 33)
- self._updateState [LOAD] (line 36)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in Comp7EntryPointTooltip.__init__ (line 17)
- RETURN in Comp7EntryPointTooltip._modeController (line 22)
- RETURN in Comp7EntryPointTooltip._seasonStateClazz (line 26)
- RETURN in Comp7EntryPointTooltip._seasonNameClazz (line 30)
- RETURN in Comp7EntryPointTooltip._getEvents (line 33)

## Name references

- dependency in Comp7EntryPointTooltip (line 13)
- IComp7Controller in Comp7EntryPointTooltip (line 13)
- ViewSettings in Comp7EntryPointTooltip.__init__ (line 16)
- R in Comp7EntryPointTooltip.__init__ (line 16)
- settings in Comp7EntryPointTooltip.__init__ (line 17)
- EntryPointTooltipModel in Comp7EntryPointTooltip.__init__ (line 17)
- super in Comp7EntryPointTooltip.__init__ (line 18)
- Comp7EntryPointTooltip in Comp7EntryPointTooltip.__init__ (line 18)
- self in Comp7EntryPointTooltip.__init__ (line 18)
- settings in Comp7EntryPointTooltip.__init__ (line 18)
- eventBanner in Comp7EntryPointTooltip.__init__ (line 18)
- self in Comp7EntryPointTooltip._modeController (line 22)
- Comp7SeasonState in Comp7EntryPointTooltip._seasonStateClazz (line 26)
- Comp7SeasonName in Comp7EntryPointTooltip._seasonNameClazz (line 30)
- super in Comp7EntryPointTooltip._getEvents (line 33)
- Comp7EntryPointTooltip in Comp7EntryPointTooltip._getEvents (line 33)
- self in Comp7EntryPointTooltip._getEvents (line 33)
- self in Comp7EntryPointTooltip._getEvents (line 33)
- self in Comp7EntryPointTooltip._getEvents (line 33)
- self in Comp7EntryPointTooltip.__onConfigChanged (line 36)
