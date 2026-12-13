# dossiers2.custom.helpers runtime API

- Module: dossiers2.custom.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:16Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### dossiers2.custom.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "ALL_NATIONS_INDEX", 
    "BONUS_MERGERS", 
    "COLLECTOR20_BADGE_IDS", 
    "COLLECTOR20_MEDAL_ID", 
    "DB_ID_TO_RECORD", 
    "INVOICE_EMITTER", 
    "LOG_SENTRY", 
    "RECORDS", 
    "RECORD_DB_IDS", 
    "RECORD_INDICES", 
    "absolute_import", 
    "convertDBIdToDossierPath", 
    "convertDossierPathToDBId", 
    "getAchievementsCache", 
    "getAllCollectorVehicles", 
    "getCache", 
    "getCollector20Config", 
    "getCollector20Requirements", 
    "getMechanicEngineerRequirements", 
    "getRecordMaxValue", 
    "getTankExpertRequirements", 
    "getVehicleCollectorRequirements", 
    "processAchievements20", 
    "time", 
    "typing", 
    "updateMechanicEngineer", 
    "updateRareAchievements", 
    "updateTankExpert", 
    "updateVehicleBoughtListAchievements", 
    "updateVehicleCollector", 
    "updateVehicleCollector20", 
    "viewitems", 
    "viewvalues"
  ]
}

### dossiers2.custom.helpers.ALL_NATIONS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.helpers.COLLECTOR20_MEDAL_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.helpers.INVOICE_EMITTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTION_APPLIER", 
    "BACKYARD", 
    "CN_BUY", 
    "CN_GIFT", 
    "COMMUNITY", 
    "DEVELOPMENT", 
    "NEGATIVE", 
    "PAYMENT_SYSTEM", 
    "PORTAL", 
    "PSS", 
    "RANGE", 
    "WG", 
    "WGCW", 
    "WOTRP"
  ], 
  "bases": []
}

### dossiers2.custom.helpers.LOG_SENTRY

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.convertDBIdToDossierPath

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.convertDossierPathToDBId

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getAchievementsCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getAllCollectorVehicles

- Kind: function
- Signature: (nationID=-1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getCollector20Config

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getCollector20Requirements

- Kind: function
- Signature: (inventoryVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getMechanicEngineerRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getRecordMaxValue

- Kind: function
- Signature: (block, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getTankExpertRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.getVehicleCollectorRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.processAchievements20

- Kind: function
- Signature: (dossierDescr, receivedItemCompDescrs, item, invoiceProcessor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateMechanicEngineer

- Kind: function
- Signature: (dossierDescr, defaultUnlocks, unlocks, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateRareAchievements

- Kind: function
- Signature: (dossierDescr, achievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateTankExpert

- Kind: function
- Signature: (dossierDescr, vehTypeFrags, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateVehicleBoughtListAchievements

- Kind: function
- Signature: (dossierDescr, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateVehicleCollector

- Kind: function
- Signature: (dossierDescr, inventoryVehicles, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.updateVehicleCollector20

- Kind: function
- Signature: (dossierDescr, inventoryVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.helpers.viewvalues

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

- dossiers2.custom.helpers — IMPORTS → time (Runtime module namespace reference)
- dossiers2.custom.helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:16Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 2 relationships.
