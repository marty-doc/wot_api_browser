# gui.shared.utils.requesters.DossierRequester runtime API

- Module: gui.shared.utils.requesters.DossierRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:44Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.DossierRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "AccountCommands", 
    "BigWorld", 
    "DossierRequester", 
    "IDossierRequester", 
    "LOG_ERROR", 
    "RequestProcessor", 
    "UserDossier", 
    "absolute_import", 
    "adisp_async", 
    "code2str", 
    "constants", 
    "dossiers2", 
    "iteritems", 
    "partial", 
    "time", 
    "viewitems"
  ]
}

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_requestCache", 
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IDossierRequester"
  ]
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester.closeUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getUserDossierRequester

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehicleDossier

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.DossierRequester.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.closeUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getUserDossierRequester

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehicleDossier

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

### gui.shared.utils.requesters.DossierRequester.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.DossierRequester.RequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RequestProcessor__cooldownCallback", 
    "cancel", 
    "isFired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.DossierRequester.RequestProcessor._RequestProcessor__cooldownCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

### gui.shared.utils.requesters.DossierRequester.RequestProcessor.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

### gui.shared.utils.requesters.DossierRequester.RequestProcessor.isFired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_UserDossier__lastResponseTime", 
    "_UserDossier__nextRequestTime", 
    "_UserDossier__processQueue", 
    "_UserDossier__processValueResponse", 
    "_UserDossier__queue", 
    "_UserDossier__request", 
    "_UserDossier__requestAccountDossier", 
    "_UserDossier__requestClanInfo", 
    "_UserDossier__requestPlayerInfo", 
    "_UserDossier__requestVehicleDossier", 
    "_UserDossier__setLastResponseTime", 
    "getAccountDossier", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getDogTag", 
    "getGlobalRating", 
    "getLayout", 
    "getLayoutState", 
    "getRankedInfo", 
    "getRated7x7Seasons", 
    "getServiceRecordCustomization", 
    "getVehicleDossier", 
    "getWTR", 
    "isAvailable", 
    "isHidden", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__nextRequestTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processValueResponse

- Kind: method
- Signature: (self, callback, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestAccountDossier

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestClanInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestPlayerInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestVehicleDossier

- Kind: method
- Signature: (self, vehCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__setLastResponseTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getAccountDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getBattleRoyaleStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getDogTag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getGlobalRating

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getLayout

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getLayoutState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getRankedInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getRated7x7Seasons

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getServiceRecordCustomization

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getVehicleDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.getWTR

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.UserDossier.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

### gui.shared.utils.requesters.DossierRequester.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.DossierRequester.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.DossierRequester.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.DossierRequester.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.DossierRequester.viewitems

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

- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.DossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.DossierRequester — INHERITS → skeletons.gui.shared.utils.requesters.IDossierRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.IDossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.IDossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.IDossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.RequestProcessor._RequestProcessor__cooldownCallback (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.RequestProcessor.cancel (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor — DECLARES_PROPERTY → gui.shared.utils.requesters.DossierRequester.RequestProcessor.isFired (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__nextRequestTime (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processQueue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processValueResponse (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestPlayerInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__setLastResponseTime (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getRankedInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_METHOD → gui.shared.utils.requesters.DossierRequester.UserDossier.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_PROPERTY → gui.shared.utils.requesters.DossierRequester.UserDossier.isAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_PROPERTY → gui.shared.utils.requesters.DossierRequester.UserDossier.isHidden (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier — DECLARES_PROPERTY → gui.shared.utils.requesters.DossierRequester.UserDossier.isValid (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester — IMPORTS → dossiers2 (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:44Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.
