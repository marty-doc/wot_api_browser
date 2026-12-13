# achievements20.settings runtime API

- Module: achievements20.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:52Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### achievements20.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Achievements20GeneralConst", 
    "AdvancedAchievementsConst"
  ]
}

### achievements20.settings.Achievements20GeneralConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALLOWED_SECTIONS", 
    "AUTO_GENERATING_RULES", 
    "EXTRA_SECTIONS", 
    "IS_LAYOUT_ENABLED", 
    "IS_LOG_SETTING_LAYOUT_ENABLED", 
    "IS_SUMMARY_ENABLED", 
    "IS_WTR_ENABLED", 
    "LAYOUT", 
    "LAYOUT_LENGTH", 
    "MAIN_SECTIONS", 
    "MANUAL_RULES", 
    "REQUIRED_COUNT_OF_BATTLES", 
    "WTR_STAGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.settings.AdvancedAchievementsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CUSTOMIZATION_ACHIEVEMENTS_ENABLED", 
    "ENABLED", 
    "EXCLUDED_CUSTOMIZATIONS", 
    "EXCLUDED_VEHICLES", 
    "VEHICLE_ACHIEVEMENTS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- achievements20.settings.Achievements20GeneralConst — INHERITS → __builtin__.object (Runtime class __bases__)
- achievements20.settings.AdvancedAchievementsConst — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:13Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
