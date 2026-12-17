# gui.battle_results.components.shared runtime API

- Module: gui.battle_results.components.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:08Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.battle_results.components.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "AchievementBlock", 
    "AchievementIcon", 
    "AchievementsBlock", 
    "BiDiStatsBlock", 
    "ClientIndexItem", 
    "FalseFlag", 
    "LOG_ERROR", 
    "MarkOnGunAchievement", 
    "PlayerNameBlock", 
    "RegularSortingBlock", 
    "SortingBlock", 
    "TrueFlag", 
    "WasInBattleItem", 
    "WasInEpicBattleItem", 
    "base", 
    "getAchievementCustomData", 
    "getVehicleLevel", 
    "makeTeamKillerText", 
    "stored_sorting"
  ]
}

### gui.battle_results.components.shared.ACHIEVEMENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

### gui.battle_results.components.shared.AchievementBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "arenaType", 
    "block", 
    "customData", 
    "description", 
    "hasRibbon", 
    "i18nValue", 
    "icon", 
    "inactive", 
    "isRare", 
    "isUnique", 
    "rank", 
    "rareIconID", 
    "setRecord", 
    "setUnique", 
    "specialIcon", 
    "title", 
    "type", 
    "vehicleLevel"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.AchievementBlock.arenaType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.block

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.customData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.hasRibbon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.i18nValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.inactive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.isRare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.rareIconID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.AchievementBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.AchievementBlock.setUnique

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.AchievementBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.AchievementBlock.specialIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementBlock.vehicleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementBlock"
}

### gui.battle_results.components.shared.AchievementIcon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "big", 
    "setRecord", 
    "small"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.AchievementIcon.big

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementIcon"
}

### gui.battle_results.components.shared.AchievementIcon.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.AchievementIcon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.AchievementIcon.small

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.AchievementIcon"
}

### gui.battle_results.components.shared.AchievementsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.AchievementsBlock.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.AchievementsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.BiDiStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "left", 
    "right"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.BiDiStatsBlock.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.shared.BiDiStatsBlock"
}

### gui.battle_results.components.shared.BiDiStatsBlock.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.shared.BiDiStatsBlock"
}

### gui.battle_results.components.shared.ClientIndexItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.shared.ClientIndexItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.ClientIndexItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.FalseFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.shared.FalseFlag._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.FalseFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IT_95X85", 
    "_MarkOnGunAchievement__damageRating", 
    "_MarkOnGunAchievement__getIconPath", 
    "_MarkOnGunAchievement__nationId", 
    "_getActualName", 
    "_readDamageRating", 
    "_readVehicleNationID", 
    "getDamageRating", 
    "getI18nValue", 
    "getIcons", 
    "getUserCondition", 
    "getVehicleNationID", 
    "setDamageRating", 
    "setVehicleNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.battle_results.components.shared.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath

- Kind: method
- Signature: (self, dir_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dir_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement._readDamageRating

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement._readVehicleNationID

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.getDamageRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.getVehicleNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.setDamageRating

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.MarkOnGunAchievement.setVehicleNationID

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.PlayerNameBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_dbID", 
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "isTeamKiller", 
    "realNameLabel", 
    "regionLabel", 
    "setPlayerInfo", 
    "setRecord", 
    "setTeamKillerInfo", 
    "tags"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.PlayerNameBlock.setPlayerInfo

- Kind: method
- Signature: (self, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.PlayerNameBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.PlayerNameBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.PlayerNameBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.PlayerNameBlock.setTeamKillerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.PlayerNameBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.RegularSortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.shared.SortingBlock"
  ]
}

### gui.battle_results.components.shared.SortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SortingBlock__setting", 
    "criteria", 
    "direction", 
    "getVO", 
    "setRecord", 
    "settingKey"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.shared.SortingBlock.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.SortingBlock"
}

### gui.battle_results.components.shared.SortingBlock.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.shared.SortingBlock"
}

### gui.battle_results.components.shared.SortingBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.SortingBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.SortingBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.SortingBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.SortingBlock.settingKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.shared.SortingBlock"
}

### gui.battle_results.components.shared.TrueFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.shared.TrueFlag._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.TrueFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.WasInBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.shared.WasInBattleItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.WasInBattleItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.WasInEpicBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.shared.WasInEpicBattleItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.shared.WasInEpicBattleItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.getAchievementCustomData

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.getVehicleLevel

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.shared.makeTeamKillerText

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.components.shared.AchievementBlock — DECLARES_METHOD → gui.battle_results.components.shared.AchievementBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_METHOD → gui.battle_results.components.shared.AchievementBlock.setUnique (Runtime class dictionary)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.arenaType (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.block (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.customData (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.description (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.hasRibbon (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.i18nValue (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.icon (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.inactive (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.isRare (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.isUnique (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.rank (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.rareIconID (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.specialIcon (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.title (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.type (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementBlock.vehicleLevel (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.AchievementIcon — DECLARES_METHOD → gui.battle_results.components.shared.AchievementIcon.setRecord (Runtime class dictionary)
- gui.battle_results.components.shared.AchievementIcon — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementIcon.big (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementIcon — DECLARES_PROPERTY → gui.battle_results.components.shared.AchievementIcon.small (Runtime property descriptor)
- gui.battle_results.components.shared.AchievementIcon — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.AchievementsBlock — DECLARES_METHOD → gui.battle_results.components.shared.AchievementsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.shared.AchievementsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.BiDiStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.BiDiStatsBlock.left (Runtime property descriptor)
- gui.battle_results.components.shared.BiDiStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.BiDiStatsBlock.right (Runtime property descriptor)
- gui.battle_results.components.shared.BiDiStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.ClientIndexItem — DECLARES_METHOD → gui.battle_results.components.shared.ClientIndexItem._convert (Runtime class dictionary)
- gui.battle_results.components.shared.ClientIndexItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.shared.FalseFlag — DECLARES_METHOD → gui.battle_results.components.shared.FalseFlag._convert (Runtime class dictionary)
- gui.battle_results.components.shared.FalseFlag — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement._getActualName (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement._readDamageRating (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement._readVehicleNationID (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.getDamageRating (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.getI18nValue (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.getIcons (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.getUserCondition (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.getVehicleNationID (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.setDamageRating (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — DECLARES_METHOD → gui.battle_results.components.shared.MarkOnGunAchievement.setVehicleNationID (Runtime class dictionary)
- gui.battle_results.components.shared.MarkOnGunAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.battle_results.components.shared.PlayerNameBlock — DECLARES_METHOD → gui.battle_results.components.shared.PlayerNameBlock.setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.shared.PlayerNameBlock — DECLARES_METHOD → gui.battle_results.components.shared.PlayerNameBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.shared.PlayerNameBlock — DECLARES_METHOD → gui.battle_results.components.shared.PlayerNameBlock.setTeamKillerInfo (Runtime class dictionary)
- gui.battle_results.components.shared.PlayerNameBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.RegularSortingBlock — INHERITS → gui.battle_results.components.shared.SortingBlock (Runtime class __bases__)
- gui.battle_results.components.shared.SortingBlock — DECLARES_METHOD → gui.battle_results.components.shared.SortingBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.shared.SortingBlock — DECLARES_METHOD → gui.battle_results.components.shared.SortingBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.SortingBlock.criteria (Runtime property descriptor)
- gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.SortingBlock.direction (Runtime property descriptor)
- gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → gui.battle_results.components.shared.SortingBlock.settingKey (Runtime property descriptor)
- gui.battle_results.components.shared.SortingBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.shared.TrueFlag — DECLARES_METHOD → gui.battle_results.components.shared.TrueFlag._convert (Runtime class dictionary)
- gui.battle_results.components.shared.TrueFlag — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.shared.WasInBattleItem — DECLARES_METHOD → gui.battle_results.components.shared.WasInBattleItem._convert (Runtime class dictionary)
- gui.battle_results.components.shared.WasInBattleItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.shared.WasInEpicBattleItem — DECLARES_METHOD → gui.battle_results.components.shared.WasInEpicBattleItem._convert (Runtime class dictionary)
- gui.battle_results.components.shared.WasInEpicBattleItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.shared — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.shared — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:08Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 63 relationships.
