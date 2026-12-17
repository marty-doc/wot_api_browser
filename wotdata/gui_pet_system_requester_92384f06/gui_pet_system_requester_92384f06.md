# gui.pet_system.requester runtime API

- Module: gui.pet_system.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:14Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.pet_system.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "INVALID_EVENT_ID", 
    "INVALID_PET_ID", 
    "IPetSystemRequester", 
    "PETS_SYSTEM_PDATA_KEY", 
    "PS_PDATA_KEYS", 
    "PetRequesterRequester", 
    "PetStateBehavior", 
    "_logger", 
    "logging", 
    "typing"
  ]
}

### gui.pet_system.requester.AbstractSyncDataRequester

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

### gui.pet_system.requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester", 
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

### gui.pet_system.requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester", 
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

### gui.pet_system.requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester", 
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

### gui.pet_system.requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester", 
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

### gui.pet_system.requester.INVALID_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.pet_system.requester.INVALID_PET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.pet_system.requester.IPetSystemRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.pet_system.requester.IPetSystemRequester.getActiveBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getActiveEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getActivePetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getAppliedBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getFirstClickedSynergyPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getSelectedName

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getSynergyLevel

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 2003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getSynergyPoints

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.getUnlockedPetIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.IPetSystemRequester.isPetUnlocked

- Kind: method
- Signature: (self, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PETS_SYSTEM_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.pet_system.requester.PS_PDATA_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE_BONUS", 
    "ACTIVE_EVENT", 
    "ACTIVE_PETID", 
    "ACTIVE_STATE_BEHAVIOR", 
    "APPLIED_BONUSES", 
    "BONUS", 
    "EVENTS_DATA", 
    "SELECTED_NAME", 
    "STORAGE", 
    "SYNERGY_FIRST_CLICK", 
    "SYNERGY_LEVEL", 
    "SYNERGY_POINTS", 
    "SYNERGY_STORAGE", 
    "UNLOCKED_PETS_IDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.requester.PetRequesterRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PetRequesterRequester__getSynergyStorage", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IPetSystemRequester"
  ]
}

### gui.pet_system.requester.PetRequesterRequester._PetRequesterRequester__getSynergyStorage

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getActiveBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getActiveEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getActivePetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getAppliedBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getFirstClickedSynergyPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getSelectedName

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getSynergyLevel

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getSynergyPoints

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.getUnlockedPetIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetRequesterRequester.isPetUnlocked

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.requester.PetStateBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.requester._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.pet_system.requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.pet_system.requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.pet_system.requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.pet_system.requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.pet_system.requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getActiveBonus (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getActiveEventID (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getActivePetID (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getBonuses (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getSelectedName (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getStateBehavior (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — DECLARES_METHOD → gui.pet_system.requester.IPetSystemRequester.isPetUnlocked (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.pet_system.requester.PS_PDATA_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester._PetRequesterRequester__getSynergyStorage (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester._preprocessValidData (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester._requestCache (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getActiveBonus (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getActiveEventID (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getActivePetID (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getBonuses (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getSelectedName (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getStateBehavior (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — DECLARES_METHOD → gui.pet_system.requester.PetRequesterRequester.isPetUnlocked (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.pet_system.requester.PetRequesterRequester — INHERITS → skeletons.gui.shared.utils.requesters.IPetSystemRequester (Runtime class __bases__)
- gui.pet_system.requester.PetStateBehavior — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.pet_system.requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.pet_system.requester — IMPORTS → logging (Runtime module namespace reference)
- gui.pet_system.requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:14Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 41 relationships.
