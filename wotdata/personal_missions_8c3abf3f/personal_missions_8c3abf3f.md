# personal_missions runtime API

- Module: personal_missions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:15Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### personal_missions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CampaignsCache", 
    "Enum", 
    "OPERATION_11_LVL_RESTRICTION", 
    "OperationsCache", 
    "PERSONAL_MISSIONS_XML_PATH", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PM3QType", 
    "PMCache", 
    "PMProgressKeys", 
    "PMStorage", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_BRANCH_TO_PM_PROGRESS_KEY", 
    "PM_FLAG", 
    "PM_REWARD_BY_DEMAND", 
    "PM_STATE", 
    "PM_SWITCHES", 
    "QuestValidationSerializer", 
    "REGULAR_OPERATION_SPEC_LVL_RESTRICTION", 
    "_createPMCache", 
    "absolute_import", 
    "g_cache", 
    "g_campaignsCache", 
    "g_operationsCache", 
    "init", 
    "isPersonalMissionsEnabled", 
    "pdc", 
    "potapov_quests", 
    "typing"
  ]
}

### personal_missions.CampaignsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCampaignInfo"
  ], 
  "bases": [
    "potapov_quests.SeasonCache"
  ]
}

### personal_missions.CampaignsCache.getCampaignInfo

- Kind: method
- Signature: (self, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.CampaignsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "campaignID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.Enum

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

### personal_missions.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.Enum", 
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

### personal_missions.OPERATION_11_LVL_RESTRICTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions.OperationsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getOperationInfo"
  ], 
  "bases": [
    "potapov_quests.TileCache"
  ]
}

### personal_missions.OperationsCache.getOperationInfo

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.OperationsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PERSONAL_MISSIONS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### personal_missions.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions.PM3QType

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

### personal_missions.PMCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "branchByMissionID", 
    "finalMissionIDByOperationIDChainID", 
    "getPersonalMissionIDByName", 
    "getPersonalMissionIDByUniqueID", 
    "getPersonalMissionNameByID", 
    "hasMission", 
    "initialMissionQuestIDByOperationIDChainID", 
    "isPersonalMission", 
    "questByPersonalMissionID", 
    "questListByOperationIDChainID"
  ], 
  "bases": [
    "potapov_quests.PQCache"
  ]
}

### personal_missions.PMCache.branchByMissionID

- Kind: method
- Signature: (self, potapovQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "potapovQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.finalMissionIDByOperationIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.getPersonalMissionIDByName

- Kind: method
- Signature: (self, missionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.getPersonalMissionIDByUniqueID

- Kind: method
- Signature: (self, uniqueQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.getPersonalMissionNameByID

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.hasMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.initialMissionQuestIDByOperationIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.isPersonalMission

- Kind: method
- Signature: (self, uniqueQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.questByPersonalMissionID

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMCache.questListByOperationIDChainID

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.PMCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.PMProgressKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PM2_PROGRESS", 
    "PM3_PROGRESS", 
    "PM4_PROGRESS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### personal_missions.PMStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQStorage"
  ]
}

### personal_missions.PM_BRANCH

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

### personal_missions.PM_BRANCH_TO_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### personal_missions.PM_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_FLAG"
  ]
}

### personal_missions.PM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_STATE"
  ]
}

### personal_missions.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### personal_missions.QuestValidationSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "deserialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

### personal_missions.QuestValidationSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions.QuestValidationSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serializedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_xml_source.py", 
    "first_line": 1356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.REGULAR_OPERATION_SPEC_LVL_RESTRICTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions._createPMCache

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
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_PQCache__tileIDchainIDToInitialPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__questUniqueIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__potapovQuestIDToQuestType", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToFinalPotapovQuestID", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "personal_missions.PMCache"
}

### personal_missions.g_operationsCache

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
  "class": "personal_missions.OperationsCache"
}

### personal_missions.init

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
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions.isPersonalMissionsEnabled

- Kind: function
- Signature: (gameParams, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameParams", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions.py", 
    "first_line": 35, 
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

- personal_missions.CampaignsCache — DECLARES_METHOD → personal_missions.CampaignsCache.getCampaignInfo (Runtime class dictionary)
- personal_missions.CampaignsCache — INHERITS → potapov_quests.SeasonCache (Runtime class __bases__)
- personal_missions.Enum — DECLARES_METHOD → personal_missions.Enum._convert (Runtime class dictionary)
- personal_missions.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions.OperationsCache — DECLARES_METHOD → personal_missions.OperationsCache.getOperationInfo (Runtime class dictionary)
- personal_missions.OperationsCache — INHERITS → potapov_quests.TileCache (Runtime class __bases__)
- personal_missions.PM3QType — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.branchByMissionID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.finalMissionIDByOperationIDChainID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.getPersonalMissionIDByName (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.getPersonalMissionIDByUniqueID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.getPersonalMissionNameByID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.hasMission (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.initialMissionQuestIDByOperationIDChainID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.isPersonalMission (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.questByPersonalMissionID (Runtime class dictionary)
- personal_missions.PMCache — DECLARES_METHOD → personal_missions.PMCache.questListByOperationIDChainID (Runtime class dictionary)
- personal_missions.PMCache — INHERITS → potapov_quests.PQCache (Runtime class __bases__)
- personal_missions.PMProgressKeys — INHERITS → __builtin__.str (Runtime class __bases__)
- personal_missions.PMProgressKeys — INHERITS → enum.Enum (Runtime class __bases__)
- personal_missions.PMStorage — INHERITS → potapov_quests.PQStorage (Runtime class __bases__)
- personal_missions.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- personal_missions.PM_FLAG — INHERITS → potapov_quests.PQ_FLAG (Runtime class __bases__)
- personal_missions.PM_STATE — INHERITS → potapov_quests.PQ_STATE (Runtime class __bases__)
- personal_missions.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- personal_missions.QuestValidationSerializer — DECLARES_METHOD → personal_missions.QuestValidationSerializer.deserialize (Runtime class dictionary)
- personal_missions.QuestValidationSerializer — INHERITS → persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- personal_missions — EXPOSES_RUNTIME_INSTANCE → personal_missions.OperationsCache (Instance found in module global namespace)
- personal_missions — EXPOSES_RUNTIME_INSTANCE → personal_missions.PMCache (Instance found in module global namespace)
- personal_missions — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- personal_missions — IMPORTS → potapov_quests (Runtime module namespace reference)
- personal_missions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:15Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 32 relationships.
