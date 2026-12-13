# Static script analysis

- Source: scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/battle_ability_alt_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: 9076f66aeb8d9e7f9430b8b5f44bd70efe8e1208
- Status: **BYTECODE_DECOMPILED**
- Module: battle_ability_alt_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleAbilityAltTooltipModel — class (line 4)
  - Bases: ViewModel
- BattleAbilityAltTooltipModel.__slots__ — assignment (line 5)
- BattleAbilityAltTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- BattleAbilityAltTooltipModel.getName — method (line 10)
  - Arguments: self
- BattleAbilityAltTooltipModel.setName — method (line 13)
  - Arguments: self; value
- BattleAbilityAltTooltipModel.getVideoName — method (line 16)
  - Arguments: self
- BattleAbilityAltTooltipModel.setVideoName — method (line 19)
  - Arguments: self; value
- BattleAbilityAltTooltipModel.getDescription — method (line 22)
  - Arguments: self
- BattleAbilityAltTooltipModel.setDescription — method (line 25)
  - Arguments: self; value
- BattleAbilityAltTooltipModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- battle_ability_alt_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- battle_ability_alt_tooltip_model.BattleAbilityAltTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- BattleAbilityAltTooltipModel.__init__ -> super().__init__ (line 8)
- BattleAbilityAltTooltipModel.__init__ -> super (line 8)
- BattleAbilityAltTooltipModel.getName -> self._getString (line 11)
- BattleAbilityAltTooltipModel.setName -> self._setString (line 14)
- BattleAbilityAltTooltipModel.getVideoName -> self._getString (line 17)
- BattleAbilityAltTooltipModel.setVideoName -> self._setString (line 20)
- BattleAbilityAltTooltipModel.getDescription -> self._getString (line 23)
- BattleAbilityAltTooltipModel.setDescription -> self._setString (line 26)
- BattleAbilityAltTooltipModel._initialize -> super()._initialize (line 29)
- BattleAbilityAltTooltipModel._initialize -> super (line 29)
- BattleAbilityAltTooltipModel._initialize -> self._addStringProperty (line 30)
- BattleAbilityAltTooltipModel._initialize -> self._addStringProperty (line 31)
- BattleAbilityAltTooltipModel._initialize -> self._addStringProperty (line 32)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self._addStringProperty [LOAD] (line 31)
- self._addStringProperty [LOAD] (line 32)

## Control flow and exception handling

- RETURN in BattleAbilityAltTooltipModel.getName (line 11)
- RETURN in BattleAbilityAltTooltipModel.getVideoName (line 17)
- RETURN in BattleAbilityAltTooltipModel.getDescription (line 23)

## Name references

- super in BattleAbilityAltTooltipModel.__init__ (line 8)
- BattleAbilityAltTooltipModel in BattleAbilityAltTooltipModel.__init__ (line 8)
- self in BattleAbilityAltTooltipModel.__init__ (line 8)
- properties in BattleAbilityAltTooltipModel.__init__ (line 8)
- commands in BattleAbilityAltTooltipModel.__init__ (line 8)
- self in BattleAbilityAltTooltipModel.getName (line 11)
- self in BattleAbilityAltTooltipModel.setName (line 14)
- value in BattleAbilityAltTooltipModel.setName (line 14)
- self in BattleAbilityAltTooltipModel.getVideoName (line 17)
- self in BattleAbilityAltTooltipModel.setVideoName (line 20)
- value in BattleAbilityAltTooltipModel.setVideoName (line 20)
- self in BattleAbilityAltTooltipModel.getDescription (line 23)
- self in BattleAbilityAltTooltipModel.setDescription (line 26)
- value in BattleAbilityAltTooltipModel.setDescription (line 26)
- super in BattleAbilityAltTooltipModel._initialize (line 29)
- BattleAbilityAltTooltipModel in BattleAbilityAltTooltipModel._initialize (line 29)
- self in BattleAbilityAltTooltipModel._initialize (line 29)
- self in BattleAbilityAltTooltipModel._initialize (line 30)
- self in BattleAbilityAltTooltipModel._initialize (line 31)
- self in BattleAbilityAltTooltipModel._initialize (line 32)
