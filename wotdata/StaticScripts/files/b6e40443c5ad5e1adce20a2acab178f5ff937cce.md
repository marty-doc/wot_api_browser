# Static script analysis

- Source: scripts/common/frontline_common/constants.py
- Source type: loose
- Package: 
- SHA-1: 9ed4bce9cad54181d8ddca2db9b32713daa7259e
- Status: **SOURCE_PARSED**
- Module: constants

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AccountSettingsKeys — class (line 4)
  - Bases: object
- AccountSettingsKeys.EVENT_KEY — assignment (line 5)
- AccountSettingsKeys.SKILL_POINTS_SHOWN — assignment (line 6)
- AccountSettingsKeys.WELCOME_SCREEN_VIEWED — assignment (line 7)
- AccountSettingsKeys.RENT_BANNER_CLICKED — assignment (line 8)
- AccountSettingsKeys.REWARD_TOKENS_RECEIVED — assignment (line 9)
- CallbackDataNames — class (line 12)
  - Bases: object
- CallbackDataNames.FL_MODIFIER — assignment (line 13)
- ACCOUNT_DEFAULT_SETTINGS — assignment (line 16)

## Imports and inheritance

- constants -> __future__ (IMPORTS, line 2)
- constants.AccountSettingsKeys -> object (INHERITS, line 4)
- constants.CallbackDataNames -> object (INHERITS, line 12)

## Function and method calls


## Attribute access

- AccountSettingsKeys.EVENT_KEY [LOAD] (line 16)
- AccountSettingsKeys.SKILL_POINTS_SHOWN [LOAD] (line 16)
- AccountSettingsKeys.WELCOME_SCREEN_VIEWED [LOAD] (line 17)
- AccountSettingsKeys.RENT_BANNER_CLICKED [LOAD] (line 18)
- AccountSettingsKeys.REWARD_TOKENS_RECEIVED [LOAD] (line 19)

## Control flow and exception handling


## Name references

- AccountSettingsKeys in constants (line 16)
- AccountSettingsKeys in constants (line 16)
- AccountSettingsKeys in constants (line 17)
- AccountSettingsKeys in constants (line 18)
- AccountSettingsKeys in constants (line 19)
- False in constants (line 18)
