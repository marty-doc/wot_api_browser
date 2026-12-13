# Static script analysis

- Source: scripts/client/comp7_core/gui/Scaleform/daapi/view/meta/Comp7PrebattleTimerMeta.pyc
- Source type: loose
- Package: 
- SHA-1: e9da0471fea2e50300d37ce6d80d5b44e9dc19cf
- Status: **BYTECODE_DECOMPILED**
- Module: Comp7PrebattleTimerMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7PrebattleTimerMeta — class (line 4)
  - Bases: PreBattleTimer
- Comp7PrebattleTimerMeta.onReadyBtnClick — method (line 6)
  - Arguments: self
- Comp7PrebattleTimerMeta.as_hideInfoS — method (line 9)
  - Arguments: self

## Imports and inheritance

- Comp7PrebattleTimerMeta -> gui.Scaleform.daapi.view.battle.shared.battle_timers (IMPORTS, line 2)
- Comp7PrebattleTimerMeta.Comp7PrebattleTimerMeta -> PreBattleTimer (INHERITS, line 4)

## Function and method calls

- Comp7PrebattleTimerMeta.onReadyBtnClick -> self._printOverrideError (line 7)
- Comp7PrebattleTimerMeta.as_hideInfoS -> self._isDAAPIInited (line 10)
- Comp7PrebattleTimerMeta.as_hideInfoS -> self.flashObject.as_hideInfo (line 11)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_hideInfo [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)

## Control flow and exception handling

- IF in Comp7PrebattleTimerMeta.as_hideInfoS (line 10)
- RETURN in Comp7PrebattleTimerMeta.as_hideInfoS (line 11)

## Name references

- self in Comp7PrebattleTimerMeta.onReadyBtnClick (line 7)
- self in Comp7PrebattleTimerMeta.as_hideInfoS (line 10)
- self in Comp7PrebattleTimerMeta.as_hideInfoS (line 11)
