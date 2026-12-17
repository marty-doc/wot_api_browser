# gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs runtime API

- Module: gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:19Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Alliances", 
    "ClassProgressAchievement", 
    "PM3QType", 
    "PM_BRANCH", 
    "ReadyForBattleALLAchievement", 
    "ReadyForBattleATSPGAchievement", 
    "ReadyForBattleAchievement", 
    "ReadyForBattleAchievement3Steps", 
    "ReadyForBattleAllianceFranceAchievement", 
    "ReadyForBattleAllianceGermanyAchievement", 
    "ReadyForBattleAllianceUSAAchievement", 
    "ReadyForBattleAllianceUSSRAchievement", 
    "ReadyForBattleAssault", 
    "ReadyForBattleFossaAssault", 
    "ReadyForBattleFossaSniper", 
    "ReadyForBattleFossaSupport", 
    "ReadyForBattleHTAchievement", 
    "ReadyForBattleLTAchievement", 
    "ReadyForBattleMTAchievement", 
    "ReadyForBattleSPGAchievement", 
    "ReadyForBattleSniper", 
    "ReadyForBattleSupport", 
    "_AB", 
    "absolute_import", 
    "getCompletedPersonalMissionsCount"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.Alliances

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FRANCE", 
    "GERMANY", 
    "USA", 
    "USSR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL", 
    "_currentProgressValue", 
    "_getUserNameCtx", 
    "_readCurrentProgressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "getI18nValue", 
    "getIconName", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getUserName", 
    "getValue", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.PM3QType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_readCurrentProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/ready_for_battle_achvs.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleATSPGAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ReadyForBattleAchievement__branch", 
    "_ReadyForBattleAchievement__classifier", 
    "_ReadyForBattleAchievement__isCurrentUserAchievement", 
    "_ReadyForBattleAchievement__name", 
    "_readCurrentProgressValue", 
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/ready_for_battle_achvs.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/ready_for_battle_achvs.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/ready_for_battle_achvs.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceFranceAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceGermanyAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceUSAAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceUSSRAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAssault

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaAssault

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaSniper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaSupport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleHTAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleLTAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleMTAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSPGAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSniper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSupport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps"
  ]
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs._AB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.getCompletedPersonalMissionsCount

- Kind: function
- Signature: (branch, classifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "branch", 
      "classifiers"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/__init__.py", 
    "first_line": 46, 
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

- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.Alliances — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ClassProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.PM3QType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleALLAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleATSPGAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceFranceAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceGermanyAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceUSAAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAllianceUSSRAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAssault — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaAssault — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaSniper — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleFossaSupport — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleHTAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleLTAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleMTAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSPGAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSniper — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleSupport — INHERITS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs.ReadyForBattleAchievement3Steps (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:19Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 37 relationships.
