# Static script analysis

- Source: scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.pyc
- Source type: loose
- Package: 
- SHA-1: 98e5681ca7f660c239a32a44c47baceb831e61b9
- Status: **BYTECODE_DECOMPILED**
- Module: rewards_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardsModel — class (line 5)
  - Bases: IconBonusModel
- RewardsModel.__slots__ — assignment (line 6)
- RewardsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=18); Num(n=0)
- RewardsModel.getStep — method (line 11)
  - Arguments: self
- RewardsModel.setStep — method (line 14)
  - Arguments: self; value
- RewardsModel.getPrice — method (line 17)
  - Arguments: self
- RewardsModel.setPrice — method (line 20)
  - Arguments: self; value
- RewardsModel.getAmount — method (line 23)
  - Arguments: self
- RewardsModel.setAmount — method (line 26)
  - Arguments: self; value
- RewardsModel.getId — method (line 29)
  - Arguments: self
- RewardsModel.setId — method (line 32)
  - Arguments: self; value
- RewardsModel.getName — method (line 35)
  - Arguments: self
- RewardsModel.setName — method (line 38)
  - Arguments: self; value
- RewardsModel.getIconName — method (line 41)
  - Arguments: self
- RewardsModel.setIconName — method (line 44)
  - Arguments: self; value
- RewardsModel.getDescription — method (line 47)
  - Arguments: self
- RewardsModel.setDescription — method (line 50)
  - Arguments: self; value
- RewardsModel.getRarity — method (line 53)
  - Arguments: self
- RewardsModel.setRarity — method (line 56)
  - Arguments: self; value
- RewardsModel.getState — method (line 59)
  - Arguments: self
- RewardsModel.setState — method (line 62)
  - Arguments: self; value
- RewardsModel._initialize — method (line 65)
  - Arguments: self

## Imports and inheritance

- rewards_model -> grinch_progression.gui.impl.gen.view_models.views.lobby.views.enums (IMPORTS, line 2)
- rewards_model -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model (IMPORTS, line 3)
- rewards_model.RewardsModel -> IconBonusModel (INHERITS, line 5)

## Function and method calls

- RewardsModel.__init__ -> super().__init__ (line 9)
- RewardsModel.__init__ -> super (line 9)
- RewardsModel.getStep -> self._getNumber (line 12)
- RewardsModel.setStep -> self._setNumber (line 15)
- RewardsModel.getPrice -> self._getNumber (line 18)
- RewardsModel.setPrice -> self._setNumber (line 21)
- RewardsModel.getAmount -> self._getNumber (line 24)
- RewardsModel.setAmount -> self._setNumber (line 27)
- RewardsModel.getId -> self._getString (line 30)
- RewardsModel.setId -> self._setString (line 33)
- RewardsModel.getName -> self._getString (line 36)
- RewardsModel.setName -> self._setString (line 39)
- RewardsModel.getIconName -> self._getString (line 42)
- RewardsModel.setIconName -> self._setString (line 45)
- RewardsModel.getDescription -> self._getString (line 48)
- RewardsModel.setDescription -> self._setString (line 51)
- RewardsModel.getRarity -> RewardRarity (line 54)
- RewardsModel.getRarity -> self._getString (line 54)
- RewardsModel.setRarity -> self._setString (line 57)
- RewardsModel.getState -> RewardState (line 60)
- RewardsModel.getState -> self._getString (line 60)
- RewardsModel.setState -> self._setString (line 63)
- RewardsModel._initialize -> super()._initialize (line 66)
- RewardsModel._initialize -> super (line 66)
- RewardsModel._initialize -> self._addNumberProperty (line 67)
- RewardsModel._initialize -> self._addNumberProperty (line 68)
- RewardsModel._initialize -> self._addNumberProperty (line 69)
- RewardsModel._initialize -> self._addStringProperty (line 70)
- RewardsModel._initialize -> self._addStringProperty (line 71)
- RewardsModel._initialize -> self._addStringProperty (line 72)
- RewardsModel._initialize -> self._addStringProperty (line 73)
- RewardsModel._initialize -> self._addStringProperty (line 74)
- RewardsModel._initialize -> self._addStringProperty (line 75)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- self._getNumber [LOAD] (line 18)
- self._setNumber [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- self._getString [LOAD] (line 36)
- self._setString [LOAD] (line 39)
- self._getString [LOAD] (line 42)
- self._setString [LOAD] (line 45)
- self._getString [LOAD] (line 48)
- self._setString [LOAD] (line 51)
- self._getString [LOAD] (line 54)
- self._setString [LOAD] (line 57)
- value.value [LOAD] (line 57)
- self._getString [LOAD] (line 60)
- self._setString [LOAD] (line 63)
- value.value [LOAD] (line 63)
- super()._initialize [LOAD] (line 66)
- self._addNumberProperty [LOAD] (line 67)
- self._addNumberProperty [LOAD] (line 68)
- self._addNumberProperty [LOAD] (line 69)
- self._addStringProperty [LOAD] (line 70)
- self._addStringProperty [LOAD] (line 71)
- self._addStringProperty [LOAD] (line 72)
- self._addStringProperty [LOAD] (line 73)
- self._addStringProperty [LOAD] (line 74)
- RewardRarity.COMMON.value [LOAD] (line 74)
- RewardRarity.COMMON [LOAD] (line 74)
- self._addStringProperty [LOAD] (line 75)
- RewardState.NOTAVAILABLE.value [LOAD] (line 75)
- RewardState.NOTAVAILABLE [LOAD] (line 75)

## Control flow and exception handling

- RETURN in RewardsModel.getStep (line 12)
- RETURN in RewardsModel.getPrice (line 18)
- RETURN in RewardsModel.getAmount (line 24)
- RETURN in RewardsModel.getId (line 30)
- RETURN in RewardsModel.getName (line 36)
- RETURN in RewardsModel.getIconName (line 42)
- RETURN in RewardsModel.getDescription (line 48)
- RETURN in RewardsModel.getRarity (line 54)
- RETURN in RewardsModel.getState (line 60)

## Name references

- super in RewardsModel.__init__ (line 9)
- RewardsModel in RewardsModel.__init__ (line 9)
- self in RewardsModel.__init__ (line 9)
- properties in RewardsModel.__init__ (line 9)
- commands in RewardsModel.__init__ (line 9)
- self in RewardsModel.getStep (line 12)
- self in RewardsModel.setStep (line 15)
- value in RewardsModel.setStep (line 15)
- self in RewardsModel.getPrice (line 18)
- self in RewardsModel.setPrice (line 21)
- value in RewardsModel.setPrice (line 21)
- self in RewardsModel.getAmount (line 24)
- self in RewardsModel.setAmount (line 27)
- value in RewardsModel.setAmount (line 27)
- self in RewardsModel.getId (line 30)
- self in RewardsModel.setId (line 33)
- value in RewardsModel.setId (line 33)
- self in RewardsModel.getName (line 36)
- self in RewardsModel.setName (line 39)
- value in RewardsModel.setName (line 39)
- self in RewardsModel.getIconName (line 42)
- self in RewardsModel.setIconName (line 45)
- value in RewardsModel.setIconName (line 45)
- self in RewardsModel.getDescription (line 48)
- self in RewardsModel.setDescription (line 51)
- value in RewardsModel.setDescription (line 51)
- RewardRarity in RewardsModel.getRarity (line 54)
- self in RewardsModel.getRarity (line 54)
- self in RewardsModel.setRarity (line 57)
- value in RewardsModel.setRarity (line 57)
- RewardState in RewardsModel.getState (line 60)
- self in RewardsModel.getState (line 60)
- self in RewardsModel.setState (line 63)
- value in RewardsModel.setState (line 63)
- super in RewardsModel._initialize (line 66)
- RewardsModel in RewardsModel._initialize (line 66)
- self in RewardsModel._initialize (line 66)
- self in RewardsModel._initialize (line 67)
- self in RewardsModel._initialize (line 68)
- self in RewardsModel._initialize (line 69)
- self in RewardsModel._initialize (line 70)
- self in RewardsModel._initialize (line 71)
- self in RewardsModel._initialize (line 72)
- self in RewardsModel._initialize (line 73)
- self in RewardsModel._initialize (line 74)
- RewardRarity in RewardsModel._initialize (line 74)
- self in RewardsModel._initialize (line 75)
- RewardState in RewardsModel._initialize (line 75)
