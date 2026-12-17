# gui.shared.gui_items.dossier.achievements.abstract.simple_progress runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.simple_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:14Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RECORD_CONFIGS", 
    "RegularAchievement", 
    "SimpleProgressAchievement", 
    "absolute_import", 
    "division"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "ICON_DEFAULT", 
    "ICON_PATH_180X180", 
    "ICON_PATH_32X32", 
    "ICON_PATH_67X71", 
    "ICON_PATH_95X85", 
    "ICON_TYPE", 
    "_RegularAchievement__getPredefinedValue", 
    "_block", 
    "_compare", 
    "_getActualName", 
    "_getDoneStatus", 
    "_isDone", 
    "_isInDossier", 
    "_isValid", 
    "_lvlUpTotalValue", 
    "_lvlUpValue", 
    "_name", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "_value", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getBigIcon", 
    "getBlock", 
    "getHugeIcon", 
    "getI18nValue", 
    "getIcon32x32", 
    "getIconName", 
    "getIcons", 
    "getLevelUpTotalValue", 
    "getLevelUpValue", 
    "getName", 
    "getNextLevelInfo", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getRecordName", 
    "getResourceName", 
    "getSection", 
    "getShowCondSeparator", 
    "getSmallIcon", 
    "getType", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "getUserWebDescription", 
    "getValue", 
    "getWeight", 
    "hasCounter", 
    "hasProgress", 
    "hasRibbon", 
    "isActive", 
    "isApproachable", 
    "isAvailableInQuest", 
    "isDone", 
    "isHidden", 
    "isInDossier", 
    "isValid", 
    "tryGetBigIcon", 
    "tryGetMediumIcon", 
    "tryGetSmallIcon"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "block", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "block", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/regular.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/simple_progress.py", 
    "first_line": 32, 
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

- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:14Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 57 relationships.
