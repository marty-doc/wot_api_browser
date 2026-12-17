# gui.prb_control.items.unit_seqs runtime API

- Module: gui.prb_control.items.unit_seqs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:04Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.prb_control.items.unit_seqs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATOR_ROSTER_SLOT_INDEXES", 
    "PlayerUnitInfo", 
    "UnitFlags", 
    "UnitsListItem", 
    "UnitsListIterator", 
    "UnitsUpdateIterator", 
    "passCensor"
  ]
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.canAssignToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getAvailableSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getRegion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getSlotsToVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 3, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getTimeJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isLegionary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_UnitFlags__flags", 
    "_UnitFlags__flagsDiff", 
    "_UnitFlags__isReady", 
    "isArenaFinished", 
    "isArenaFinishedChanged", 
    "isChanged", 
    "isDevMode", 
    "isExternalLegionariesMatchingChanged", 
    "isExternalLocked", 
    "isExternalLockedStateChanged", 
    "isFinishAssembling", 
    "isFinishAssemblingStateChanged", 
    "isFreezed", 
    "isInArena", 
    "isInArenaChanged", 
    "isInExternalLegionariesMatching", 
    "isInIdle", 
    "isInQueue", 
    "isInQueueChanged", 
    "isInSearch", 
    "isLocked", 
    "isLockedStateChanged", 
    "isOnlyRosterWaitChanged", 
    "isOpened", 
    "isOpenedStateChanged", 
    "isReady", 
    "isSearchStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinishedChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isDevMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLegionariesMatchingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssemblingStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInArenaChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInExternalLegionariesMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInQueueChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isOnlyRosterWaitChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isOpenedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitFlags.isSearchStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitsListItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "cfdUnitID", 
    "commandSize", 
    "creator", 
    "description", 
    "extra", 
    "flags", 
    "isRosterSet", 
    "peripheryID", 
    "playersCount", 
    "rating", 
    "unitMgrID", 
    "update", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.unit_seqs.UnitsListItem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitsListItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmdrRating", 
      "unit"
    ], 
    "code_flags": 75, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_seqs.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.items.unit_seqs.UnitsListIterator

- Kind: function
- Signature: (requester, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "requester", 
      "data"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_seqs.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.UnitsUpdateIterator

- Kind: function
- Signature: (requester, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "requester", 
      "data"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_seqs.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.unit_seqs.passCensor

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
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

- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.unit_seqs.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_seqs.UnitsListItem — DECLARES_METHOD → gui.prb_control.items.unit_seqs.UnitsListItem.update (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitsListItem — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:04Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 48 relationships.
