# ClientUnitMgr runtime API

- Module: ClientUnitMgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:57Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### ClientUnitMgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CMD_NAMES", 
    "ClientUnit", 
    "ClientUnitBrowser", 
    "ClientUnitMgr", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "UNIT_BROWSER_CMD", 
    "UNIT_BROWSER_TYPE", 
    "UNIT_ERROR", 
    "UNIT_SLOT", 
    "UnitClientAPI", 
    "UnitRosterSlot", 
    "absolute_import", 
    "iteritems", 
    "listvalues", 
    "pickle"
  ]
}

### ClientUnitMgr.ClientUnit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_addPlayer", 
    "_changePlayerRole", 
    "_clearVehicle", 
    "_closeSlot", 
    "_delProfileVehicle", 
    "_giveLeadership", 
    "_openSlot", 
    "_removePlayer", 
    "_setEstimatedTimeInQueue", 
    "_setProfileVehicle", 
    "_setReadyMask", 
    "_setUnitFlags", 
    "_setVehicle", 
    "_setVehicleList", 
    "_unpackPlayer", 
    "_unpackVehicleDict", 
    "arePlayersReady", 
    "clearAutoSearchFlags", 
    "destroy", 
    "getComment", 
    "getCreator", 
    "getCreatorDBID", 
    "getEstimatedTimeInQueue", 
    "getExtra", 
    "getFlags", 
    "getFreeSlots", 
    "getLegionarySlots", 
    "getMemberVehicles", 
    "getMembers", 
    "getModalTimestamp", 
    "getPlayer", 
    "getPlayerSlotIdx", 
    "getPlayerSlots", 
    "getPlayers", 
    "getPrebattleType", 
    "getProfiles", 
    "getReadyMask", 
    "getRoster", 
    "getRosterTypeID", 
    "getSelectedVehicleLevels", 
    "getVehicles", 
    "isEvent", 
    "isOccupied", 
    "isPlayerReadyInSlot", 
    "isPrebattlesSquad", 
    "isRosterSet", 
    "isSlotClosed", 
    "isSlotDisabled", 
    "isSlotFree", 
    "isSquad", 
    "lock", 
    "removeAutoSearchFlags", 
    "setAutoSearchFlags", 
    "setComment", 
    "setModalTimestamp", 
    "unlock", 
    "unpackOps", 
    "updateUnitExtras"
  ], 
  "bases": [
    "UnitBase.UnitBase"
  ]
}

### ClientUnitMgr.ClientUnit._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### ClientUnitMgr.ClientUnit._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "roleFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newLeaderDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "estimatedTimeInQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "vehCompDescr", 
      "vehOutfitCD", 
      "seasonType", 
      "marksOnGun", 
      "prestigeLevel", 
      "stFrags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "vehTypeCompDescr", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "vehShortList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.arePlayersReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getCreatorDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getLegionarySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getMemberVehicles

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getModalTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getPlayer

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getPlayerSlotIdx

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getPlayerSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getProfiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getReadyMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getRosterTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getSelectedVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isOccupied

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isPlayerReadyInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isPrebattlesSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isRosterSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isSlotClosed

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isSlotDisabled

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isSlotFree

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strComment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.setModalTimestamp

- Kind: method
- Signature: (self, serverTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverTimestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnit.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnit.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "left", 
    "onError", 
    "onResultsSet", 
    "onResultsUpdate", 
    "recenter", 
    "refresh", 
    "right", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientUnitMgr.ClientUnitBrowser.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.left

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.onError

- Kind: method
- Signature: (self, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.onResultsSet

- Kind: method
- Signature: (self, pickledBrowserResultsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pickledBrowserResultsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.onResultsUpdate

- Kind: method
- Signature: (self, pickledBrowserUpdatesDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pickledBrowserUpdatesDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.recenter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetRating", 
      "unitTypeFlags", 
      "showOtherLocations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.right

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitTypeFlags", 
      "showOtherLocations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitBrowser.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClientUnitMgr__getNextRequestID", 
    "_callAPI", 
    "_clearUnit", 
    "_doUnitCmd", 
    "_restore", 
    "clear", 
    "doCustomUnitCmd", 
    "invite", 
    "join", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "setAllRosterSlots", 
    "unit"
  ], 
  "bases": [
    "AccountUnitAPI.UnitClientAPI"
  ]
}

### ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr._clearUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "uint64Arg", 
      "int32Arg", 
      "strArg", 
      "unitMgrID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      "0"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr._restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "unitMgrID", 
      "uint64Arg", 
      "int32Arg", 
      "strArg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-2"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.onUnitError

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "unitMgrID", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.onUnitNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "notifyCode", 
      "notifyString", 
      "argsList"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.onUnitUpdate

- Kind: method
- Signature: (self, unitMgrID, packedUnit, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "packedUnit", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.setAllRosterSlots

- Kind: method
- Signature: (self, rosterDefsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosterDefsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.ClientUnitMgr.unit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

### ClientUnitMgr.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ClientUnitMgr.UNIT_BROWSER_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEFT", 
    "REFRESH", 
    "RIGHT"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_BROWSER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### ClientUnitMgr.UNIT_SLOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### ClientUnitMgr.UnitClientAPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_callAPI", 
    "_callUnitAPI", 
    "_doCreate", 
    "_doUnitCmd", 
    "assign", 
    "closeSlot", 
    "create", 
    "createBattleRoyaleSquad", 
    "createEpicSquad", 
    "createEventSquad", 
    "createFunRandomSquad", 
    "createMapboxSquad", 
    "createSquad", 
    "createSquadByPrbType", 
    "createSquadByQueueType", 
    "doUnitCmd", 
    "fit", 
    "getUnitMgrID", 
    "giveLeadership", 
    "invite", 
    "join", 
    "kick", 
    "leave", 
    "lockUnit", 
    "openUnit", 
    "reassign", 
    "setAllRosterSlots", 
    "setArenaType", 
    "setComment", 
    "setDevMode", 
    "setGameplaysMask", 
    "setMember", 
    "setReady", 
    "setRosterSlot", 
    "setVehicle", 
    "setVehicleList", 
    "setVehicleType", 
    "startAutoSearch", 
    "startBattle", 
    "stopAutoSearch", 
    "stopBattle", 
    "unassign", 
    "unfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientUnitMgr.UnitClientAPI._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI._callUnitAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI._doCreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prebattleType", 
      "queueType", 
      "unitExtrasInitStr", 
      "modeExtrasStr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "uint64Arg", 
      "int32Arg", 
      "strArg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.assign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.closeSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "isClosed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createEpicSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createEventSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createFunRandomSquad

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createMapboxSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createSquadByPrbType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prbType", 
      "queueType", 
      "unitExtrasInitStr", 
      "modeExtrasStr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.createSquadByQueueType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "unitExtrasInitStr", 
      "modeExtrasStr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientUnitCmdID", 
      "argInt64", 
      "argInt32", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.fit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.getUnitMgrID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.giveLeadership

- Kind: method
- Signature: (self, memberDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.kick

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.lockUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.openUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.reassign

- Kind: method
- Signature: (self, playerID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setAllRosterSlots

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setArenaType

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strComment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setDevMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDevMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameplaysMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setMember

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isReady", 
      "resetVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setRosterSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "rosterSlotIdx", 
      "vehTypeID", 
      "nationNames", 
      "levels", 
      "vehClassNames"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.list>", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "setReady"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setVehicleList

- Kind: method
- Signature: (self, vehicleList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.setVehicleType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.startAutoSearch

- Kind: method
- Signature: (self, userFilterFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userFilterFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.startBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "gameplaysMask", 
      "arenaTypeID", 
      "stopAutoSearch", 
      "startBattleUnitCmd", 
      "extraModeData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "0", 
      "False", 
      "2", 
      ""
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.stopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.stopBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stopBattleUnitCmd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.unassign

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitClientAPI.unfit

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientUnitMgr.UnitClientAPI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountUnitAPI.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientUnitMgr.UnitRosterSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

### ClientUnitMgr.iteritems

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

### ClientUnitMgr.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.left (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onError (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onResultsSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.onResultsUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.recenter (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.refresh (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.right (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.subscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — DECLARES_METHOD → ClientUnitMgr.ClientUnitBrowser.unsubscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._callAPI (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._clearUnit (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr._restore (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.invite (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.join (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitCallOk (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitError (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitNotify (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.onUnitUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_METHOD → ClientUnitMgr.ClientUnitMgr.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr — DECLARES_PROPERTY → ClientUnitMgr.ClientUnitMgr.unit (Runtime property descriptor)
- ClientUnitMgr.ClientUnitMgr — INHERITS → AccountUnitAPI.UnitClientAPI (Runtime class __bases__)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._addPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._changePlayerRole (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._clearVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._closeSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._delProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._giveLeadership (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._openSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._removePlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setUnitFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._setVehicleList (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._unpackPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.arePlayersReady (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.destroy (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getCreator (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getCreatorDBID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getExtra (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getFreeSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getLegionarySlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getMemberVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getMembers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayerSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPlayers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getPrebattleType (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getProfiles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getRoster (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getRosterTypeID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.getVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isEvent (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isOccupied (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isRosterSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotClosed (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotDisabled (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSlotFree (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.isSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.lock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.setModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.unlock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.unpackOps (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — DECLARES_METHOD → ClientUnitMgr.ClientUnit.updateUnitExtras (Runtime class dictionary)
- ClientUnitMgr.ClientUnit — INHERITS → UnitBase.UnitBase (Runtime class __bases__)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._callAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._callUnitAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._doCreate (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.assign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.closeSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.create (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createEpicSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createEventSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createFunRandomSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createMapboxSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquadByPrbType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.createSquadByQueueType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.fit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.getUnitMgrID (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.giveLeadership (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.invite (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.join (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.kick (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.leave (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.lockUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.openUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.reassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setArenaType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setComment (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setDevMode (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setGameplaysMask (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setMember (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setReady (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setRosterSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicleList (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.setVehicleType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.startAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.startBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.stopAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.stopBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.unassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — DECLARES_METHOD → ClientUnitMgr.UnitClientAPI.unfit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.UnitRosterSlot — INHERITS → UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)
- ClientUnitMgr — IMPORTS → Event (Runtime module namespace reference)
- ClientUnitMgr — IMPORTS → future.moves.pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:57Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 133 relationships.
