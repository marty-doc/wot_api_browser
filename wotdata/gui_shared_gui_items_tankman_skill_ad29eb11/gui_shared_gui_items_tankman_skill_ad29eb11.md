# gui.shared.gui_items.tankman_skill runtime API

- Module: gui.shared.gui_items.tankman_skill
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:52Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.tankman_skill

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BROTHERHOOD_SKILL_NAME", 
    "COMMANDER_BONUS", 
    "CONST_CONTAINER", 
    "CustomSkills", 
    "EMPTY_STRING", 
    "GUIItem", 
    "ISkill", 
    "ISkillData", 
    "ISkillPresenter", 
    "MAX_SKILL_LEVEL", 
    "R", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SkillLearnState", 
    "SkillTypeName", 
    "TankmanSkill", 
    "_Skill", 
    "_SkillData", 
    "_SkillPresenter", 
    "absolute_import", 
    "backport", 
    "getIsRelevantForRole", 
    "getIsSkillEnable", 
    "getSkilLevel", 
    "getSkillLearnedState", 
    "getSkillRoleType", 
    "getSkillStates", 
    "getTankmanSkill", 
    "skill_presenter_helper", 
    "typing"
  ]
}

### gui.shared.gui_items.tankman_skill.BROTHERHOOD_SKILL_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.tankman_skill.COMMANDER_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CustomSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOM_CREW_MAP", 
    "OFFSPRING_BROTHERHOOD", 
    "SABATON_BROTHERHOOD", 
    "WITCHES_BROTHERHOOD", 
    "YHA_BROTHERHOOD", 
    "_getCustomSkill", 
    "getCustomSkill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.tankman_skill.CustomSkills._getCustomSkill

- Kind: method
- Signature: (skillName, customCrewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CustomSkills", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "customCrewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.CustomSkills.getCustomSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.CustomSkills", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skillName", 
      "tankman", 
      "customCrewName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.tankman_skill.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.tankman_skill.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.GUIItem"
}

### gui.shared.gui_items.tankman_skill.ISkill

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

### gui.shared.gui_items.tankman_skill.ISkill.crewCustomName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

### gui.shared.gui_items.tankman_skill.ISkill.customName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

### gui.shared.gui_items.tankman_skill.ISkill.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkill"
}

### gui.shared.gui_items.tankman_skill.ISkillData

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

### gui.shared.gui_items.tankman_skill.ISkillData.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isLearned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsMajor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isRelevant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isSkillActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.isZero

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.learnState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.roleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.setIsSkillActive

- Kind: method
- Signature: (self, isSkillActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData", 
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

### gui.shared.gui_items.tankman_skill.ISkillData.skillRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.tankmanRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillData.typeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillData"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter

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

### gui.shared.gui_items.tankman_skill.ISkillPresenter.altDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.altInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.bigIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.currentLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.extensionLessIconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.maxLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.ISkillPresenter.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill.ISkillPresenter"
}

### gui.shared.gui_items.tankman_skill.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.tankman_skill.SkillLearnState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS", 
    "MAJOR", 
    "UNLEARNED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.tankman_skill.SkillTypeName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.tankman_skill.TankmanSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.tankman_skill._SkillData", 
    "gui.shared.gui_items.tankman_skill._SkillPresenter"
  ]
}

### gui.shared.gui_items.tankman_skill._Skill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_crewCustomName", 
    "_customName", 
    "_name", 
    "crewCustomName", 
    "customName", 
    "name"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem", 
    "skeletons.gui.skill.ISkill"
  ]
}

### gui.shared.gui_items.tankman_skill._Skill.crewCustomName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

### gui.shared.gui_items.tankman_skill._Skill.customName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

### gui.shared.gui_items.tankman_skill._Skill.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._Skill"
}

### gui.shared.gui_items.tankman_skill._SkillData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_isEnable", 
    "_isRelevant", 
    "_isSkillActive", 
    "_isZero", 
    "_learnState", 
    "_level", 
    "_roleType", 
    "_skillRole", 
    "_tankmanRole", 
    "_typeName", 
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
    "gui.shared.gui_items.tankman_skill._Skill", 
    "skeletons.gui.skill.ISkillData"
  ]
}

### gui.shared.gui_items.tankman_skill._SkillData.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isLearned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsMajor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isRelevant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isSkillActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.isZero

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.learnState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.roleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.setIsSkillActive

- Kind: method
- Signature: (self, isSkillActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSkillActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill._SkillData.skillRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.tankmanRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillData.typeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillData"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter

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
    "gui.shared.gui_items.tankman_skill._Skill", 
    "skeletons.gui.skill.ISkillPresenter"
  ]
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.altDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.altInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.bigIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.currentLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.extensionLessIconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.maxLvlDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill._SkillPresenter.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.tankman_skill._SkillPresenter"
}

### gui.shared.gui_items.tankman_skill.getIsRelevantForRole

- Kind: function
- Signature: (skillName, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getIsSkillEnable

- Kind: function
- Signature: (skillName, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "roles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getSkilLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skillName", 
      "tdescr", 
      "skillLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getSkillLearnedState

- Kind: function
- Signature: (skillName, skillRole, tankmanRole, skills, bonusSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankmanRole", 
      "skills", 
      "bonusSkills"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getSkillRoleType

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getSkillStates

- Kind: function
- Signature: (skillName, skillRole, tankman, tdescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "tdescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.tankman_skill.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "proxy", 
      "customCrewName", 
      "level", 
      "tankmanRole"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.CustomSkills — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CustomSkills._getCustomSkill (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CustomSkills — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.CustomSkills.getCustomSkill (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.CustomSkills — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_METHOD → gui.shared.gui_items.tankman_skill.ISkillData.setIsSkillActive (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isEnable (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isLearned (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsBonus (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isLearnedAsMajor (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isMaxLevel (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isRelevant (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isSituational (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isSkillActive (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.isZero (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.learnState (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.level (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.roleType (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.skillRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.tankmanRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillData.typeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillData — INHERITS → skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.altDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.altInfo (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.bigIconPath (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.currentLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.description (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.extensionLessIconName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.icon (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.maxLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkillPresenter.userName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkillPresenter — INHERITS → skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.ISkill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkill.crewCustomName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkill.customName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill.ISkill.name (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill.ISkill — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.SkillLearnState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.TankmanSkill — INHERITS → gui.shared.gui_items.tankman_skill._SkillData (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill.TankmanSkill — INHERITS → gui.shared.gui_items.tankman_skill._SkillPresenter (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_METHOD → gui.shared.gui_items.tankman_skill._SkillData.setIsSkillActive (Runtime class dictionary)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isEnable (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isLearned (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsBonus (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isLearnedAsMajor (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isMaxLevel (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isRelevant (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isSituational (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isSkillActive (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.isZero (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.learnState (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.level (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.roleType (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.skillRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.tankmanRole (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillData.typeName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillData — INHERITS → gui.shared.gui_items.tankman_skill._Skill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillData — INHERITS → skeletons.gui.skill.ISkillData (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.altDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.altInfo (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.bigIconPath (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.currentLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.description (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.extensionLessIconName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.icon (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.maxLvlDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._SkillPresenter.userName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._SkillPresenter — INHERITS → gui.shared.gui_items.tankman_skill._Skill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._SkillPresenter — INHERITS → skeletons.gui.skill.ISkillPresenter (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._Skill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._Skill.crewCustomName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._Skill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._Skill.customName (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._Skill — DECLARES_PROPERTY → gui.shared.gui_items.tankman_skill._Skill.name (Runtime property descriptor)
- gui.shared.gui_items.tankman_skill._Skill — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill._Skill — INHERITS → skeletons.gui.skill.ISkill (Runtime class __bases__)
- gui.shared.gui_items.tankman_skill — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.tankman_skill — IMPORTS → gui.shared.utils.skill_presenter_helper (Runtime module namespace reference)
- gui.shared.gui_items.tankman_skill — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:52Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 95 relationships.
