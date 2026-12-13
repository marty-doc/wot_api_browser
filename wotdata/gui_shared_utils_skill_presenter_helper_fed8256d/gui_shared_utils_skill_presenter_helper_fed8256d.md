# gui.shared.utils.skill_presenter_helper runtime API

- Module: gui.shared.utils.skill_presenter_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:48Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.shared.utils.skill_presenter_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_STRING", 
    "LOG_WARNING", 
    "R", 
    "absolute_import", 
    "backport", 
    "getSkillAltDescription", 
    "getSkillAltInfo", 
    "getSkillBigIconPath", 
    "getSkillCurrentLvlDescription", 
    "getSkillDescrArgs", 
    "getSkillIconName", 
    "getSkillMaxLvlDescription", 
    "getSkillTypeName", 
    "getSkillUserDescription", 
    "getSkillUserName", 
    "getSkillsConfig", 
    "typing"
  ]
}

### gui.shared.utils.skill_presenter_helper.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.skill_presenter_helper.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillAltDescription

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillAltInfo

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillBigIconPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillCurrentLvlDescription

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillDescrArgs

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillIconName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillMaxLvlDescription

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillTypeName

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillUserDescription

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillUserName

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.skill_presenter_helper.getSkillsConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.skill_presenter_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.utils.skill_presenter_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:48Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 2 relationships.
