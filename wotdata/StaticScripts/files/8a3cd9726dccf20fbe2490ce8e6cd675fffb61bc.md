# Static script analysis

- Source: scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleTimerMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 22281060e758341e89e334422fdd67570c34f446
- Status: **BYTECODE_DECOMPILED**
- Module: FrontlineBattleTimerMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FrontlineBattleTimerMeta — class (line 4)
  - Bases: BattleTimer
- FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS — method (line 6)
  - Arguments: self; minutes; seconds; timeFactor
- FrontlineBattleTimerMeta.as_enableOvertimeS — method (line 10)
  - Arguments: self; enabled

## Imports and inheritance

- FrontlineBattleTimerMeta -> gui.Scaleform.daapi.view.battle.shared.battle_timers (IMPORTS, line 2)
- FrontlineBattleTimerMeta.FrontlineBattleTimerMeta -> BattleTimer (INHERITS, line 4)

## Function and method calls

- FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS -> self._isDAAPIInited (line 7)
- FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS -> self.flashObject.as_setTotalTimeWithSeconds (line 8)
- FrontlineBattleTimerMeta.as_enableOvertimeS -> self._isDAAPIInited (line 11)
- FrontlineBattleTimerMeta.as_enableOvertimeS -> self.flashObject.as_enableOvertime (line 12)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setTotalTimeWithSeconds [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_enableOvertime [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)

## Control flow and exception handling

- IF in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 7)
- RETURN in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 8)
- IF in FrontlineBattleTimerMeta.as_enableOvertimeS (line 11)
- RETURN in FrontlineBattleTimerMeta.as_enableOvertimeS (line 12)

## Name references

- self in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 7)
- self in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 8)
- minutes in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 8)
- seconds in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 8)
- timeFactor in FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (line 8)
- self in FrontlineBattleTimerMeta.as_enableOvertimeS (line 11)
- self in FrontlineBattleTimerMeta.as_enableOvertimeS (line 12)
- enabled in FrontlineBattleTimerMeta.as_enableOvertimeS (line 12)
