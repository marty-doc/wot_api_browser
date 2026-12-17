# potapov_quests runtime API

- Module: potapov_quests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:27Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### potapov_quests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ALLIANCES_TAGS", 
    "COMMON_ROLE", 
    "COMMON_ROLE_TO_ROLE_TYPE", 
    "ClassifierByAlliance", 
    "ClassifierByClass", 
    "ClassifierByRole", 
    "EVENT_TYPE", 
    "Enum", 
    "HAS_PM1_COMPLETED_TOKEN", 
    "HAS_PM2_COMPLETED_TOKEN", 
    "HAS_PM3_COMPLETED_TOKEN", 
    "HAS_PM4_COMPLETED_TOKEN", 
    "IClassifier", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_DEFS_PATH", 
    "ItemsPrices", 
    "LOG_ERROR", 
    "MAP_BRANCH_NAME_TO_COMPLETED_TOKEN", 
    "PERSONAL_MISSION_2_FINAL_PAWN_COST", 
    "PERSONAL_MISSION_2_FREE_TOKEN_NAME", 
    "PERSONAL_MISSION_FINAL_PAWN_COST", 
    "PERSONAL_MISSION_FREE_TOKEN_NAME", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "POTAPOV_QUEST_COMPLETED_TOKENS", 
    "POTAPOV_QUEST_XML_PATH", 
    "PQCache", 
    "PQStorage", 
    "PQType", 
    "PQ_BRANCH", 
    "PQ_FLAG", 
    "PQ_REWARD_BY_DEMAND", 
    "PQ_STATE", 
    "PQ_SWITCHES", 
    "ResMgr", 
    "SeasonCache", 
    "SoftException", 
    "TileCache", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_RESTRICTION_MAX_LEVEL", 
    "VEHICLE_RESTRICTION_MIN_LEVEL", 
    "_ALLOWED_TAG_NAMES", 
    "_FALLOUT_BATTLE_TAGS", 
    "_MAP_BRANCH_TO_CLASSIFIER", 
    "_readTags", 
    "_xml", 
    "absolute_import", 
    "g_cache", 
    "g_seasonCache", 
    "g_tileCache", 
    "getQuestBranchByQuestName", 
    "i18n", 
    "init", 
    "intern", 
    "isPotapovQuestBranchEnabled", 
    "isPotapovQuestBranchTileAndMissionEnabled", 
    "isPotapovQuestEnabled", 
    "isPotapovQuestTileEnabled", 
    "isWithoutAwardListBranchQuest", 
    "nations", 
    "quest_xml_source", 
    "struct", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

### potapov_quests.COMMON_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "ALL_ORDER", 
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT"
  ], 
  "bases": []
}

### potapov_quests.ClassifierByAlliance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

### potapov_quests.ClassifierByAlliance.classificationAttr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByAlliance"
}

### potapov_quests.ClassifierByAlliance.matchVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ClassifierByAlliance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ClassifierByClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

### potapov_quests.ClassifierByClass.classificationAttr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByClass"
}

### potapov_quests.ClassifierByClass.matchVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ClassifierByClass", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ClassifierByRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

### potapov_quests.ClassifierByRole.classificationAttr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByRole"
}

### potapov_quests.ClassifierByRole.matchVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ClassifierByRole", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### potapov_quests.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.HAS_PM1_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.HAS_PM2_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.HAS_PM3_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.HAS_PM4_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.IClassifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.IClassifier.classificationAttr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.IClassifier"
}

### potapov_quests.IClassifier.matchVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.IClassifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### potapov_quests.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### potapov_quests.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### potapov_quests.ItemsPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.ItemsPrices._tuplePrice

- Kind: method
- Signature: (priceInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "priceInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.getCrystalPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.getPrice

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.getPrices

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.getSpecialItemPrices

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyCode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.hasPriceIn

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.intersect

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "itemToPriceGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.tryGetPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.ItemsPrices.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.LOG_ERROR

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

### potapov_quests.MAP_BRANCH_NAME_TO_COMPLETED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### potapov_quests.PERSONAL_MISSION_2_FINAL_PAWN_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### potapov_quests.PERSONAL_MISSION_2_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.PERSONAL_MISSION_FINAL_PAWN_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### potapov_quests.PERSONAL_MISSION_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### potapov_quests.PM_BRANCH_TO_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### potapov_quests.POTAPOV_QUEST_COMPLETED_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### potapov_quests.POTAPOV_QUEST_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### potapov_quests.PQCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PQCache__readQuestList", 
    "branchByPotapovQuestID", 
    "finalPotapovQuestIDByTileIDChainID", 
    "getPotapovQuestIDByName", 
    "getPotapovQuestIDByUniqueID", 
    "getPotapovQuestNameByQuestID", 
    "getPotapovQuests", 
    "hasPotapovQuest", 
    "initialPotapovQuestIDByTileIDChainID", 
    "isPotapovQuest", 
    "questByPotapovQuestID", 
    "questByUniqueQuestID", 
    "questListByTileIDChainID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.PQCache._PQCache__readQuestList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "auxData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.branchByPotapovQuestID

- Kind: method
- Signature: (self, potapovQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "potapovQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.finalPotapovQuestIDByTileIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.getPotapovQuestIDByName

- Kind: method
- Signature: (self, questName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.getPotapovQuestIDByUniqueID

- Kind: method
- Signature: (self, uniqueQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.getPotapovQuestNameByQuestID

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.getPotapovQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.hasPotapovQuest

- Kind: method
- Signature: (self, potapovQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "potapovQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.initialPotapovQuestIDByTileIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.isPotapovQuest

- Kind: method
- Signature: (self, uniqueQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.questByPotapovQuestID

- Kind: method
- Signature: (self, potapovQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "potapovQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.questByUniqueQuestID

- Kind: method
- Signature: (self, uniqueQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQCache.questListByTileIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "completedPQIDs", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "makeCompDescr", 
    "pop", 
    "unlockedPQIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.PQStorage.completedPQIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.pop

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQStorage.unlockedPQIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "addAwardListQuestID", 
    "addAwardListQuestInfo", 
    "addQuestID", 
    "addQuestInfo", 
    "advice", 
    "areRequiredQuestsUnlockedOrSelectable", 
    "branch", 
    "branchName", 
    "chainID", 
    "classifier", 
    "description", 
    "generalQuestID", 
    "getMajorTag", 
    "id", 
    "internalID", 
    "isBranchWithAwardListQuests", 
    "isBranchWithoutAwardListQuests", 
    "isFinal", 
    "isInitial", 
    "mainAwardListQuestID", 
    "mainAwardListQuestInfo", 
    "mainQuestID", 
    "mainQuestInfo", 
    "maxLevel", 
    "maySelectQuest", 
    "minLevel", 
    "requiredUnlocks", 
    "rewardByDemand", 
    "shortUserString", 
    "tags", 
    "tileID", 
    "tryUnlockNextTile", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.PQType.areRequiredQuestsUnlockedOrSelectable

- Kind: method
- Signature: (self, unlockedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQType.getMajorTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQType.maySelectQuest

- Kind: method
- Signature: (self, unlockedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQType.tryUnlockNextTile

- Kind: method
- Signature: (self, potapovQuestsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "potapovQuestsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQ_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ALL_NAMES", 
    "BRANCH_TO_OPERATION_IDS", 
    "MUTUAL_EXCLUSION_BRANCHES", 
    "NAME_TO_TYPE", 
    "OPERATION_ID_TO_BRANCH", 
    "PERSONAL_MISSION_2", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "PM1_NAME", 
    "PM2_NAME", 
    "PM3_NAME", 
    "PM4_NAME", 
    "PM_CAMPAIGNS_IDS", 
    "QUEST_GROUPS", 
    "REGULAR", 
    "TYPE_TO_NAME", 
    "WITHOUT_AWARD_LIST_BRANCHES", 
    "WITH_AWARD_LIST_BRANCHES", 
    "convertBranchNameToSeasonID", 
    "convertNameToType"
  ], 
  "bases": []
}

### potapov_quests.PQ_BRANCH.convertBranchNameToSeasonID

- Kind: method
- Signature: (cls, branchName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQ_BRANCH", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQ_BRANCH.convertNameToType

- Kind: method
- Signature: (cls, branches)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.PQ_BRANCH", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branches"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.PQ_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NONE", 
    "PAUSE"
  ], 
  "bases": []
}

### potapov_quests.PQ_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_REWARDS_GOTTEN", 
    "COMPLETED", 
    "MAIN_REWARD_GOTTEN", 
    "NEED_GET_ADD_REWARD", 
    "NEED_GET_ALL_REWARDS", 
    "NEED_GET_MAIN_REWARD", 
    "NEED_GET_REWARD", 
    "NEXT_STATE", 
    "NONE", 
    "UNLOCKED"
  ], 
  "bases": []
}

### potapov_quests.PQ_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DISABLED_PM_MISSIONS", 
    "DISABLED_PM_OPERATIONS", 
    "IS_PM2_QUEST_ENABLED", 
    "IS_PM3_QUEST_ENABLED", 
    "IS_PM4_QUEST_ENABLED", 
    "IS_PM_BATTLE_PROGRESS_ENABLED", 
    "IS_REGULAR_QUEST_ENABLED", 
    "MAP_BRANCH_NAME_TO_SWITCH_NAME", 
    "WITHOUT_AWARD_LIST_SWITCHERS"
  ], 
  "bases": []
}

### potapov_quests.SeasonCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SeasonCache__readSeasons", 
    "getSeasonInfo"
  ], 
  "bases": []
}

### potapov_quests.SeasonCache._SeasonCache__readSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.SeasonCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.SeasonCache.getSeasonInfo

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.SeasonCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### potapov_quests.TileCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TileCache__readTiles", 
    "getTileInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### potapov_quests.TileCache._TileCache__readTiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.TileCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.TileCache.getTileInfo

- Kind: method
- Signature: (self, tileID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "potapov_quests.TileCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tileID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.VEHICLE_RESTRICTION_MAX_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### potapov_quests.VEHICLE_RESTRICTION_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### potapov_quests._readTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.g_cache

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### potapov_quests.g_tileCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_TileCache__tilesInfo", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "potapov_quests.TileCache"
}

### potapov_quests.getQuestBranchByQuestName

- Kind: function
- Signature: (questName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### potapov_quests.isPotapovQuestBranchEnabled

- Kind: function
- Signature: (gameParams, branchName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "branchName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.isPotapovQuestBranchTileAndMissionEnabled

- Kind: function
- Signature: (gameParams, pqType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "pqType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.isPotapovQuestEnabled

- Kind: function
- Signature: (gameParams, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.isPotapovQuestTileEnabled

- Kind: function
- Signature: (gameParams, pqType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "pqType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.isWithoutAwardListBranchQuest

- Kind: function
- Signature: (questName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/potapov_quests.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### potapov_quests.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### potapov_quests.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- potapov_quests.ClassifierByAlliance — DECLARES_METHOD → potapov_quests.ClassifierByAlliance.matchVehicle (Runtime class dictionary)
- potapov_quests.ClassifierByAlliance — DECLARES_PROPERTY → potapov_quests.ClassifierByAlliance.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByAlliance — INHERITS → potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.ClassifierByClass — DECLARES_METHOD → potapov_quests.ClassifierByClass.matchVehicle (Runtime class dictionary)
- potapov_quests.ClassifierByClass — DECLARES_PROPERTY → potapov_quests.ClassifierByClass.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByClass — INHERITS → potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.ClassifierByRole — DECLARES_METHOD → potapov_quests.ClassifierByRole.matchVehicle (Runtime class dictionary)
- potapov_quests.ClassifierByRole — DECLARES_PROPERTY → potapov_quests.ClassifierByRole.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByRole — INHERITS → potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.Enum — DECLARES_METHOD → potapov_quests.Enum._convert (Runtime class dictionary)
- potapov_quests.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.IClassifier — DECLARES_METHOD → potapov_quests.IClassifier.matchVehicle (Runtime class dictionary)
- potapov_quests.IClassifier — DECLARES_PROPERTY → potapov_quests.IClassifier.classificationAttr (Runtime property descriptor)
- potapov_quests.IClassifier — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices._tuplePrice (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.copy (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.get (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.getPrice (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.getPrices (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.hasPriceIn (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.intersect (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.items (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.override (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.tryGetPrice (Runtime class dictionary)
- potapov_quests.ItemsPrices — DECLARES_METHOD → potapov_quests.ItemsPrices.update (Runtime class dictionary)
- potapov_quests.ItemsPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache._PQCache__readQuestList (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.branchByPotapovQuestID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.finalPotapovQuestIDByTileIDChainID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.getPotapovQuestIDByName (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.getPotapovQuestIDByUniqueID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.getPotapovQuestNameByQuestID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.getPotapovQuests (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.hasPotapovQuest (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.initialPotapovQuestIDByTileIDChainID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.isPotapovQuest (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.questByPotapovQuestID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.questByUniqueQuestID (Runtime class dictionary)
- potapov_quests.PQCache — DECLARES_METHOD → potapov_quests.PQCache.questListByTileIDChainID (Runtime class dictionary)
- potapov_quests.PQCache — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.completedPQIDs (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.get (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.items (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.iteritems (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.keys (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.makeCompDescr (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.pop (Runtime class dictionary)
- potapov_quests.PQStorage — DECLARES_METHOD → potapov_quests.PQStorage.unlockedPQIDs (Runtime class dictionary)
- potapov_quests.PQStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.PQType — DECLARES_METHOD → potapov_quests.PQType.areRequiredQuestsUnlockedOrSelectable (Runtime class dictionary)
- potapov_quests.PQType — DECLARES_METHOD → potapov_quests.PQType.getMajorTag (Runtime class dictionary)
- potapov_quests.PQType — DECLARES_METHOD → potapov_quests.PQType.maySelectQuest (Runtime class dictionary)
- potapov_quests.PQType — DECLARES_METHOD → potapov_quests.PQType.tryUnlockNextTile (Runtime class dictionary)
- potapov_quests.PQType — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.PQ_BRANCH — DECLARES_METHOD → potapov_quests.PQ_BRANCH.convertBranchNameToSeasonID (Runtime class dictionary)
- potapov_quests.PQ_BRANCH — DECLARES_METHOD → potapov_quests.PQ_BRANCH.convertNameToType (Runtime class dictionary)
- potapov_quests.SeasonCache — DECLARES_METHOD → potapov_quests.SeasonCache._SeasonCache__readSeasons (Runtime class dictionary)
- potapov_quests.SeasonCache — DECLARES_METHOD → potapov_quests.SeasonCache.getSeasonInfo (Runtime class dictionary)
- potapov_quests.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- potapov_quests.TileCache — DECLARES_METHOD → potapov_quests.TileCache._TileCache__readTiles (Runtime class dictionary)
- potapov_quests.TileCache — DECLARES_METHOD → potapov_quests.TileCache.getTileInfo (Runtime class dictionary)
- potapov_quests.TileCache — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- potapov_quests — EXPOSES_RUNTIME_INSTANCE → potapov_quests.TileCache (Instance found in module global namespace)
- potapov_quests — IMPORTS → ResMgr (Runtime module namespace reference)
- potapov_quests — IMPORTS → helpers.i18n (Runtime module namespace reference)
- potapov_quests — IMPORTS → items._xml (Runtime module namespace reference)
- potapov_quests — IMPORTS → items.vehicles (Runtime module namespace reference)
- potapov_quests — IMPORTS → nations (Runtime module namespace reference)
- potapov_quests — IMPORTS → quest_xml_source (Runtime module namespace reference)
- potapov_quests — IMPORTS → struct (Runtime module namespace reference)
- potapov_quests — IMPORTS → time (Runtime module namespace reference)
- potapov_quests — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:27Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 75 relationships.
