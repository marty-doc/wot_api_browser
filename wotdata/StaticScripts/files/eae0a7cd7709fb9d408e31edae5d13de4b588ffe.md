# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: 3680315aa04e7dd79ec5c9279140a94cfb593948
- Status: **BYTECODE_DECOMPILED**
- Module: ho_challenge_token_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TokenType — class (line 5)
  - Bases: Enum
- TokenType.MASTERY — assignment (line 6)
- TokenType.SIMPLE — assignment (line 7)
- HoChallengeTokenTooltipModel — class (line 10)
  - Bases: ViewModel
- HoChallengeTokenTooltipModel.__slots__ — assignment (line 11)
- HoChallengeTokenTooltipModel.__init__ — method (line 13)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- HoChallengeTokenTooltipModel.getTokenType — method (line 16)
  - Arguments: self
- HoChallengeTokenTooltipModel.setTokenType — method (line 19)
  - Arguments: self; value
- HoChallengeTokenTooltipModel.getMissionsAmount — method (line 22)
  - Arguments: self
- HoChallengeTokenTooltipModel.setMissionsAmount — method (line 25)
  - Arguments: self; value
- HoChallengeTokenTooltipModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- ho_challenge_token_tooltip_model -> enum (IMPORTS, line 2)
- ho_challenge_token_tooltip_model -> frameworks.wulf (IMPORTS, line 3)
- ho_challenge_token_tooltip_model.TokenType -> Enum (INHERITS, line 5)
- ho_challenge_token_tooltip_model.HoChallengeTokenTooltipModel -> ViewModel (INHERITS, line 10)

## Function and method calls

- HoChallengeTokenTooltipModel.__init__ -> super().__init__ (line 14)
- HoChallengeTokenTooltipModel.__init__ -> super (line 14)
- HoChallengeTokenTooltipModel.getTokenType -> TokenType (line 17)
- HoChallengeTokenTooltipModel.getTokenType -> self._getString (line 17)
- HoChallengeTokenTooltipModel.setTokenType -> self._setString (line 20)
- HoChallengeTokenTooltipModel.getMissionsAmount -> self._getNumber (line 23)
- HoChallengeTokenTooltipModel.setMissionsAmount -> self._setNumber (line 26)
- HoChallengeTokenTooltipModel._initialize -> super()._initialize (line 29)
- HoChallengeTokenTooltipModel._initialize -> super (line 29)
- HoChallengeTokenTooltipModel._initialize -> self._addStringProperty (line 30)
- HoChallengeTokenTooltipModel._initialize -> self._addNumberProperty (line 31)

## Attribute access

- super().__init__ [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- value.value [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self._addNumberProperty [LOAD] (line 31)

## Control flow and exception handling

- RETURN in HoChallengeTokenTooltipModel.getTokenType (line 17)
- RETURN in HoChallengeTokenTooltipModel.getMissionsAmount (line 23)

## Name references

- super in HoChallengeTokenTooltipModel.__init__ (line 14)
- HoChallengeTokenTooltipModel in HoChallengeTokenTooltipModel.__init__ (line 14)
- self in HoChallengeTokenTooltipModel.__init__ (line 14)
- properties in HoChallengeTokenTooltipModel.__init__ (line 14)
- commands in HoChallengeTokenTooltipModel.__init__ (line 14)
- TokenType in HoChallengeTokenTooltipModel.getTokenType (line 17)
- self in HoChallengeTokenTooltipModel.getTokenType (line 17)
- self in HoChallengeTokenTooltipModel.setTokenType (line 20)
- value in HoChallengeTokenTooltipModel.setTokenType (line 20)
- self in HoChallengeTokenTooltipModel.getMissionsAmount (line 23)
- self in HoChallengeTokenTooltipModel.setMissionsAmount (line 26)
- value in HoChallengeTokenTooltipModel.setMissionsAmount (line 26)
- super in HoChallengeTokenTooltipModel._initialize (line 29)
- HoChallengeTokenTooltipModel in HoChallengeTokenTooltipModel._initialize (line 29)
- self in HoChallengeTokenTooltipModel._initialize (line 29)
- self in HoChallengeTokenTooltipModel._initialize (line 30)
- self in HoChallengeTokenTooltipModel._initialize (line 31)
