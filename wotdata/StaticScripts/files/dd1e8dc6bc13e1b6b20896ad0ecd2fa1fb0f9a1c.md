# Static script analysis

- Source: scripts/client/gui/server_events/cond_formatters/challenges/constants.pyc
- Source type: loose
- Package: 
- SHA-1: 4c1a0264cd0a965a76d8ff95c89c9fabe3491f9d
- Status: **BYTECODE_DECOMPILED**
- Module: constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CONDITION_TEXT_RES — assignment (line 5)
- DEFAULT_CONDITION_TEXT_RES — assignment (line 6)
- DEFAULT_CONDITION_TITLE_TEXT_RES — assignment (line 7)
- ACHIEVEMENT_TEXT_RES — assignment (line 8)
- TextResKey — class (line 10)
  - Bases: str; Enum
- TextResKey.EVENT_COUNT — assignment (line 11)
- TextResKey.MIN_DISTANCE — assignment (line 12)
- TextResKey.MAX_DISTANCE — assignment (line 13)
- TextResKey.TITLE — assignment (line 14)
- TextResKey.LIMITED_TIME — assignment (line 15)
- TextResKey.WHILE_ENEMY_INVISIBLE — assignment (line 16)
- TextResKey.WHILE_INVISIBLE — assignment (line 17)
- TextResKey.WHILE_FULL_HEALTH — assignment (line 18)
- TextResKey.RAMMING — assignment (line 19)
- TextResKey.TOTAL — assignment (line 20)
- TextResKey.WITHIN_VIEW_RANGE — assignment (line 21)
- TextResKey.COMPARE_WITH_MAX_HEALTH — assignment (line 22)
- TextResKey.CLASSES_DIVERSITY — assignment (line 23)
- TextResKey.CLASSES — assignment (line 24)
- TemplateParam — class (line 27)
  - Bases: str; Enum
- TemplateParam.GOAL — assignment (line 28)
- TemplateParam.DISTANCE — assignment (line 29)
- TemplateParam.TIME_LIMIT — assignment (line 30)
- TemplateParam.CLASS_COUNT — assignment (line 31)
- TemplateParam.VEHICLE_CLASS — assignment (line 32)
- ConditionIcon — class (line 35)
  - Bases: str; Enum
- ConditionIcon.DEFAULT — assignment (line 36)
- ConditionIcon.COMPLEX — assignment (line 37)
- ConditionIcon.DAMAGE_BLOCK — assignment (line 38)
- ConditionIcon.TOP — assignment (line 39)
- ConditionIcon.KILL_VEHICLES — assignment (line 40)
- ConditionIcon.DISCOVER — assignment (line 41)
- ConditionIcon.HURT_VEHICLES — assignment (line 42)
- ConditionIcon.RAM — assignment (line 43)
- ConditionIcon.HIT — assignment (line 44)
- ConditionIcon.ACHIEVEMENT — assignment (line 45)
- ConditionIcon.MODULE_CRIT — assignment (line 46)
- CHALLENGES_BATTLE_RESULT_ICONS — assignment (line 49)

## Imports and inheritance

- constants -> __future__ (IMPORTS, line 2)
- constants -> enum (IMPORTS, line 3)
- constants -> gui.impl.gen.resources (IMPORTS, line 4)
- constants.TextResKey -> str (INHERITS, line 10)
- constants.TextResKey -> Enum (INHERITS, line 10)
- constants.TemplateParam -> str (INHERITS, line 27)
- constants.TemplateParam -> Enum (INHERITS, line 27)
- constants.ConditionIcon -> str (INHERITS, line 35)
- constants.ConditionIcon -> Enum (INHERITS, line 35)

## Function and method calls


## Attribute access

- R.strings.challenges.condition [LOAD] (line 5)
- R.strings.challenges [LOAD] (line 5)
- R.strings [LOAD] (line 5)
- R.strings.challenges.condition.unknown [LOAD] (line 6)
- R.strings.challenges.condition [LOAD] (line 6)
- R.strings.challenges [LOAD] (line 6)
- R.strings [LOAD] (line 6)
- R.strings.challenges.condition.unknown.title [LOAD] (line 7)
- R.strings.challenges.condition.unknown [LOAD] (line 7)
- R.strings.challenges.condition [LOAD] (line 7)
- R.strings.challenges [LOAD] (line 7)
- R.strings [LOAD] (line 7)
- R.strings.achievements [LOAD] (line 8)
- R.strings [LOAD] (line 8)
- ConditionIcon.DAMAGE_BLOCK [LOAD] (line 49)
- ConditionIcon.HURT_VEHICLES [LOAD] (line 50)
- ConditionIcon.KILL_VEHICLES [LOAD] (line 51)
- ConditionIcon.DISCOVER [LOAD] (line 52)
- ConditionIcon.MODULE_CRIT [LOAD] (line 53)
- ConditionIcon.DISCOVER [LOAD] (line 54)
- ConditionIcon.HURT_VEHICLES [LOAD] (line 55)
- ConditionIcon.HIT [LOAD] (line 56)

## Control flow and exception handling


## Name references

- R in constants (line 5)
- R in constants (line 6)
- R in constants (line 7)
- R in constants (line 8)
- ConditionIcon in constants (line 49)
- ConditionIcon in constants (line 50)
- ConditionIcon in constants (line 51)
- ConditionIcon in constants (line 52)
- ConditionIcon in constants (line 53)
- ConditionIcon in constants (line 54)
- ConditionIcon in constants (line 55)
- ConditionIcon in constants (line 56)
