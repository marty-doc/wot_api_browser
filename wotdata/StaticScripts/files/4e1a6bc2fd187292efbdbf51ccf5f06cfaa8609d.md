# Static script analysis

- Source: scripts/client/comp7/gui/Scaleform/daapi/view/lobby/rally/action_button_state_vo.pyc
- Source type: loose
- Package: 
- SHA-1: e10879f23e2dc9ef1f612b22ae156c602cae878c
- Status: **BYTECODE_DECOMPILED**
- Module: action_button_state_vo

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- unitRestrictionsGetter — function (line 9)
  - Arguments: comp7Ctrl
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='comp7Ctrl', value=Name(id='IComp7Controller', ctx=Load()))], starargs=None, kwargs=None)

## Imports and inheritance

- action_button_state_vo -> __future__ (IMPORTS, line 2)
- action_button_state_vo -> gui.impl (IMPORTS, line 3)
- action_button_state_vo -> gui.impl.gen (IMPORTS, line 4)
- action_button_state_vo -> gui.prb_control.settings (IMPORTS, line 5)
- action_button_state_vo -> helpers (IMPORTS, line 6)
- action_button_state_vo -> skeletons.gui.game_control (IMPORTS, line 7)

## Function and method calls

- unitRestrictionsGetter -> backport.text (line 11)
- unitRestrictionsGetter -> R.strings.comp7_ext.unit.message.rankRangeRestriction (line 11)
- unitRestrictionsGetter -> backport.text (line 12)
- unitRestrictionsGetter -> R.strings.comp7_ext.unit.message.modeOffline (line 12)

## Attribute access

- UNIT_RESTRICTION.RANK_RESTRICTION [LOAD] (line 11)
- UNIT_RESTRICTION.MODE_OFFLINE [LOAD] (line 12)
- backport.text [LOAD] (line 11)
- R.strings.comp7_ext.unit.message.rankRangeRestriction [LOAD] (line 11)
- R.strings.comp7_ext.unit.message [LOAD] (line 11)
- R.strings.comp7_ext.unit [LOAD] (line 11)
- R.strings.comp7_ext [LOAD] (line 11)
- R.strings [LOAD] (line 11)
- backport.text [LOAD] (line 12)
- R.strings.comp7_ext.unit.message.modeOffline [LOAD] (line 12)
- R.strings.comp7_ext.unit.message [LOAD] (line 12)
- R.strings.comp7_ext.unit [LOAD] (line 12)
- R.strings.comp7_ext [LOAD] (line 12)
- R.strings [LOAD] (line 12)

## Control flow and exception handling

- RETURN in unitRestrictionsGetter (line 11)

## Name references

- UNIT_RESTRICTION in unitRestrictionsGetter (line 11)
- UNIT_RESTRICTION in unitRestrictionsGetter (line 12)
- backport in unitRestrictionsGetter (line 11)
- R in unitRestrictionsGetter (line 11)
- backport in unitRestrictionsGetter (line 12)
- R in unitRestrictionsGetter (line 12)
