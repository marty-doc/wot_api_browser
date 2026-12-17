# skeletons.gui.skill runtime API

- Module: skeletons.gui.skill
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:32Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### skeletons.gui.skill

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ISkill", 
    "ISkillData", 
    "ISkillPresenter", 
    "TYPE_CHECKING", 
    "absolute_import"
  ]
}

### skeletons.gui.skill.ISkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "crewCustomName", 
    "customName", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.skill.ISkill.crewCustomName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkill"
}

### skeletons.gui.skill.ISkill.customName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkill"
}

### skeletons.gui.skill.ISkill.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkill"
}

### skeletons.gui.skill.ISkillData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "isEnable", 
    "isLearned", 
    "isLearnedAsBonus", 
    "isLearnedAsMajor", 
    "isMaxLevel", 
    "isRelevant", 
    "isSituational", 
    "isSkillActive", 
    "isZero", 
    "learnState", 
    "level", 
    "roleType", 
    "setIsSkillActive", 
    "skillRole", 
    "tankmanRole", 
    "typeName"
  ], 
  "bases": [
    "skeletons.gui.skill.ISkill"
  ]
}

### skeletons.gui.skill.ISkillData.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isLearned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isLearnedAsBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isLearnedAsMajor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isRelevant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isSkillActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.isZero

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.learnState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.roleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.setIsSkillActive

- Kind: method
- Signature: (self, isSkillActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.skill.ISkillData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSkillActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/skill.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.skill.ISkillData.skillRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.tankmanRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillData.typeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillData"
}

### skeletons.gui.skill.ISkillPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "altDescription", 
    "altInfo", 
    "bigIconPath", 
    "currentLvlDescription", 
    "description", 
    "extensionLessIconName", 
    "icon", 
    "maxLvlDescription", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "skeletons.gui.skill.ISkill"
  ]
}

### skeletons.gui.skill.ISkillPresenter.altDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.altInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.bigIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.currentLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.extensionLessIconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.maxLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.ISkillPresenter.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.skill.ISkillPresenter"
}

### skeletons.gui.skill.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.skill.ISkillData — DECLARES_METHOD → skeletons.gui.skill.ISkillData.setIsSkillActive (Runtime class dictionary)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isEnable (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isLearned (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isLearnedAsBonus (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isLearnedAsMajor (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isMaxLevel (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isRelevant (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isSituational (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isSkillActive (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.isZero (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.learnState (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.level (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.roleType (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.skillRole (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.tankmanRole (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — DECLARES_PROPERTY → skeletons.gui.skill.ISkillData.typeName (Runtime property descriptor)
- skeletons.gui.skill.ISkillData — INHERITS → skeletons.gui.skill.ISkill (Runtime class __bases__)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.altDescription (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.altInfo (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.bigIconPath (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.currentLvlDescription (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.description (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.extensionLessIconName (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.icon (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.maxLvlDescription (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.shortDescription (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — DECLARES_PROPERTY → skeletons.gui.skill.ISkillPresenter.userName (Runtime property descriptor)
- skeletons.gui.skill.ISkillPresenter — INHERITS → skeletons.gui.skill.ISkill (Runtime class __bases__)
- skeletons.gui.skill.ISkill — DECLARES_PROPERTY → skeletons.gui.skill.ISkill.crewCustomName (Runtime property descriptor)
- skeletons.gui.skill.ISkill — DECLARES_PROPERTY → skeletons.gui.skill.ISkill.customName (Runtime property descriptor)
- skeletons.gui.skill.ISkill — DECLARES_PROPERTY → skeletons.gui.skill.ISkill.name (Runtime property descriptor)
- skeletons.gui.skill.ISkill — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:32Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 32 relationships.
