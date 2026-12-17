# gui.shared.utils.requesters.QuestsProgressRequester runtime API

- Module: gui.shared.utils.requesters.QuestsProgressRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:38Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.QuestsProgressRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BaseDelta", 
    "BigWorld", 
    "IItemsCache", 
    "PMProgressKeys", 
    "PM_BRANCH_TO_PM_PROGRESS_KEY", 
    "PersonalMissionsProgressRequester", 
    "QUEST_DELTAS_COMPLETION", 
    "QUEST_DELTAS_PROGRESS", 
    "QuestDeltasSettings", 
    "QuestsProgressRequester", 
    "Token", 
    "_QuestCompletionDelta", 
    "_QuestProgressDelta", 
    "_QuestsProgressRequester", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "events_helpers", 
    "functools", 
    "iteritems", 
    "logging", 
    "namedtuple", 
    "personal_missions", 
    "typing", 
    "wg_async"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "_hasEntryChanged", 
    "_initializePrevValues", 
    "_removeOutdatedValues", 
    "clear", 
    "eventsCache", 
    "getPrevValue", 
    "hasDiff", 
    "update", 
    "updatePrevValueToCurrentValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._hasEntryChanged

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._initializePrevValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._removeOutdatedValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.getPrevValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.hasDiff

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.updatePrevValueToCurrentValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache"
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache"
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache"
}

### gui.shared.utils.requesters.QuestsProgressRequester.PMProgressKeys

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

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PersonalMissionProgress", 
    "_DefaultLastWomanIDs", 
    "_PersonalMissionsProgressRequester__getQuestsData", 
    "_PersonalMissionsProgressRequester__getReqularProgress", 
    "clear", 
    "getActiveCampaigns", 
    "getConditionsProgressByID", 
    "getPersonalMissionProgress", 
    "getPersonalMissionsFreeSlots", 
    "getSelectedPersonalMissionsIDs", 
    "getTankmanLastIDs", 
    "isCampaignActive", 
    "request"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getConditionsProgressByID

- Kind: method
- Signature: (self, conditionsProgressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionsProgressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getPersonalMissionProgress

- Kind: method
- Signature: (self, pqType, personalMissionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pqType", 
      "personalMissionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "removedCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getTankmanLastIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.isCampaignActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QUEST_DELTAS_COMPLETION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.QuestsProgressRequester.QUEST_DELTAS_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_saveToSettings"
  ], 
  "bases": [
    "UserDict.IterableUserDict"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings._saveToSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/quest_deltas_settings.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DefaultFuncKey", 
    "_QuestsProgressRequester__getQuestsRewards", 
    "_preprocessValidData", 
    "addFilterFunc", 
    "clear", 
    "getLastViewedProgress", 
    "getQuestCompletionChanged", 
    "getQuestProgress", 
    "getQuestsData", 
    "hasQuestDelayedRewards", 
    "hasQuestProgressed", 
    "markQuestProgressAsViewed"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester._QuestsProgressRequester__getQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.addFilterFunc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "DefaultFunc"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getLastViewedProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestCompletionChanged

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.hasQuestProgressed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.markQuestProgressAsViewed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Token(expireTime, count)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expireTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Token object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.Token", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Token object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.Token"
}

### gui.shared.utils.requesters.QuestsProgressRequester.Token.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester.Token"
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "clear", 
    "getQuestCompletionChanged", 
    "markVisited", 
    "questFilter"
  ], 
  "bases": [
    "gui.shared.utils.requesters.common.BaseDelta"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.getQuestCompletionChanged

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.markVisited

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.questFilter

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue"
  ], 
  "bases": [
    "gui.shared.utils.requesters.common.BaseDelta"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_QuestsProgressRequester__getToken", 
    "_requestCache", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenNames", 
    "getTokensData", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester._QuestsProgressRequester__getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokensData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.utils.requesters.QuestsProgressRequester.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.QuestsProgressRequester.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._hasEntryChanged (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._initializePrevValues (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta._removeOutdatedValues (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.getPrevValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.hasDiff (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.update (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta.updatePrevValueToCurrentValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.BaseDelta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.QuestsProgressRequester.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.PMProgressKeys — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.PMProgressKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getActiveCampaigns (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getConditionsProgressByID (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getPersonalMissionProgress (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.getTankmanLastIDs (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.isCampaignActive (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.PersonalMissionsProgressRequester — INHERITS → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings._saveToSettings (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestDeltasSettings — INHERITS → UserDict.IterableUserDict (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester._QuestsProgressRequester__getQuestsRewards (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.addFilterFunc (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestCompletionChanged (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestProgress (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.getQuestsData (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.hasQuestProgressed (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester.markQuestProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.QuestsProgressRequester — INHERITS → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.Token._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.Token._make (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester.Token._replace (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.QuestsProgressRequester.Token.count (Runtime property descriptor)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.QuestsProgressRequester.Token.expireTime (Runtime property descriptor)
- gui.shared.utils.requesters.QuestsProgressRequester.Token — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.getQuestCompletionChanged (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.markVisited (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta.questFilter (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestCompletionDelta — INHERITS → gui.shared.utils.requesters.common.BaseDelta (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestProgressDelta — INHERITS → gui.shared.utils.requesters.common.BaseDelta (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester._QuestsProgressRequester__getToken (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokenNames (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — DECLARES_METHOD → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester.getTokensData (Runtime class dictionary)
- gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.QuestsProgressRequester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → copy (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → functools (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → gui.server_events.events_helpers (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → personal_missions (Runtime module namespace reference)
- gui.shared.utils.requesters.QuestsProgressRequester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:38Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 84 relationships.
