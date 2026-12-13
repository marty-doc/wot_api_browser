# gui.shared.utils.requesters.recycle_bin_requester runtime API

- Module: gui.shared.utils.requesters.recycle_bin_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:47Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.recycle_bin_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IRecycleBinRequester", 
    "RESTORE_VEHICLE_TYPE", 
    "RecycleBinRequester", 
    "VehicleRestoreInfo", 
    "_VehicleRestoreInfo", 
    "absolute_import", 
    "namedtuple", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankman

- Kind: method
- Signature: (self, invID, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankmen

- Kind: method
- Signature: (self, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehicleRestoreInfo

- Kind: method
- Signature: (self, intCD, restoreDuration, restoreCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehiclesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.vehiclesBuffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RESTORE_VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTION", 
    "PREMIUM"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_requestCache", 
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRecycleBinRequester"
  ]
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankman

- Kind: method
- Signature: (self, invID, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankmen

- Kind: method
- Signature: (self, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehicleRestoreInfo

- Kind: method
- Signature: (self, intCD, restoreDuration, restoreCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehiclesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.vehiclesBuffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleRestoreInfo__getTimeGone", 
    "getRestoreCooldownTimeLeft", 
    "getRestoreTimeLeft", 
    "isInCooldown", 
    "isLimited", 
    "isRestorePossible", 
    "isUnlimited"
  ], 
  "bases": [
    "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
  ]
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo._VehicleRestoreInfo__getTimeGone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isLimited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isUnlimited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VehicleRestoreInfo(restoreType, changedAt, restoreDuration, restoreCooldown)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "changedAt", 
    "restoreCooldown", 
    "restoreDuration", 
    "restoreType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VehicleRestoreInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VehicleRestoreInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.changedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

### gui.shared.utils.requesters.recycle_bin_requester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.recycle_bin_requester.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRecycleBinRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo._VehicleRestoreInfo__getTimeGone (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreCooldownTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isInCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isLimited (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isRestorePossible (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isUnlimited (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo — INHERITS → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._make (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_METHOD → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._replace (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.changedAt (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreCooldown (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreDuration (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreType (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.recycle_bin_requester — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:47Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
