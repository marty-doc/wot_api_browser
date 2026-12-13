# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_fail_model.pyc
- Source type: loose
- Package: 
- SHA-1: 88d6686581f816fa1c53ead657a1b1aa4f288990
- Status: **BYTECODE_DECOMPILED**
- Module: challenges_fail_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ChallengesFailModel — class (line 4)
  - Bases: NotificationBaseModel
- ChallengesFailModel.__slots__ — assignment (line 5)
- ChallengesFailModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=1)
- ChallengesFailModel.getChallengeName — method (line 10)
  - Arguments: self
- ChallengesFailModel.setChallengeName — method (line 13)
  - Arguments: self; value
- ChallengesFailModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- challenges_fail_model -> gui.impl.gen.view_models.common.notification_base_model (IMPORTS, line 2)
- challenges_fail_model.ChallengesFailModel -> NotificationBaseModel (INHERITS, line 4)

## Function and method calls

- ChallengesFailModel.__init__ -> super().__init__ (line 8)
- ChallengesFailModel.__init__ -> super (line 8)
- ChallengesFailModel.getChallengeName -> self._getString (line 11)
- ChallengesFailModel.setChallengeName -> self._setString (line 14)
- ChallengesFailModel._initialize -> super()._initialize (line 17)
- ChallengesFailModel._initialize -> super (line 17)
- ChallengesFailModel._initialize -> self._addStringProperty (line 18)
- ChallengesFailModel._initialize -> self._addCommand (line 19)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)
- self.onClick [STORE] (line 19)
- self._addCommand [LOAD] (line 19)

## Control flow and exception handling

- RETURN in ChallengesFailModel.getChallengeName (line 11)
- ATTRIBUTE_ASSIGNMENT in ChallengesFailModel._initialize (line 19)

## Name references

- super in ChallengesFailModel.__init__ (line 8)
- ChallengesFailModel in ChallengesFailModel.__init__ (line 8)
- self in ChallengesFailModel.__init__ (line 8)
- properties in ChallengesFailModel.__init__ (line 8)
- commands in ChallengesFailModel.__init__ (line 8)
- self in ChallengesFailModel.getChallengeName (line 11)
- self in ChallengesFailModel.setChallengeName (line 14)
- value in ChallengesFailModel.setChallengeName (line 14)
- super in ChallengesFailModel._initialize (line 17)
- ChallengesFailModel in ChallengesFailModel._initialize (line 17)
- self in ChallengesFailModel._initialize (line 17)
- self in ChallengesFailModel._initialize (line 18)
- self in ChallengesFailModel._initialize (line 19)
- self in ChallengesFailModel._initialize (line 19)
