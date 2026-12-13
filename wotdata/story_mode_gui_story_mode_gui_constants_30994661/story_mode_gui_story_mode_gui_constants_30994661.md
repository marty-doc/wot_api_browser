# story_mode.gui.story_mode_gui_constants runtime API

- Module: story_mode.gui.story_mode_gui_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:43Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### story_mode.gui.story_mode_gui_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY", 
    "BONUS_ORDER", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "INFO_PAGE_STORY_MODE", 
    "INFO_PAGE_STORY_MODE_EVENT", 
    "IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON", 
    "IS_STORY_MODE_FADE_IN_OUT_ON", 
    "PREBATTLE_ACTION_NAME", 
    "SELECTOR_BATTLE_TYPES", 
    "STORY_MODE_FADE_IN_DURATION", 
    "STORY_MODE_FADE_OUT_DURATION", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "settings", 
    "views"
  ]
}

### story_mode.gui.story_mode_gui_constants.ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.story_mode_gui_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.story_mode_gui_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.story_mode_gui_constants.ConstInjector"
}

### story_mode.gui.story_mode_gui_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.story_mode_gui_constants.ConstInjector"
}

### story_mode.gui.story_mode_gui_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.story_mode_gui_constants.ConstInjector"
}

### story_mode.gui.story_mode_gui_constants.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STORY_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.story_mode_gui_constants.INFO_PAGE_STORY_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.story_mode_gui_constants.INFO_PAGE_STORY_MODE_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.story_mode_gui_constants.IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.story_mode_gui_constants.IS_STORY_MODE_FADE_IN_OUT_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.story_mode_gui_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.story_mode_gui_constants.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.story_mode_gui_constants.STORY_MODE_FADE_IN_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.gui.story_mode_gui_constants.STORY_MODE_FADE_OUT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.gui.story_mode_gui_constants.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.story_mode_gui_constants.ConstInjector — DECLARES_METHOD → story_mode.gui.story_mode_gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- story_mode.gui.story_mode_gui_constants.ConstInjector — DECLARES_METHOD → story_mode.gui.story_mode_gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- story_mode.gui.story_mode_gui_constants.ConstInjector — DECLARES_METHOD → story_mode.gui.story_mode_gui_constants.ConstInjector.inject (Runtime class dictionary)
- story_mode.gui.story_mode_gui_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.story_mode_gui_constants — IMPORTS → gui.Scaleform.daapi.settings.views (Runtime module namespace reference)
- story_mode.gui.story_mode_gui_constants — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:43Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
