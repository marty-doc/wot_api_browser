# nation_change runtime API

- Module: nation_change
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### nation_change

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CONFIG_XML_PATH", 
    "ITEM_DEFS_PATH", 
    "NationChangeSettings", 
    "PDATA_NATION_CHANGE_VEHICLE_DOSSIER_KEY", 
    "UNDEFINED_ID", 
    "absolute_import", 
    "findVehicleNationGroupId", 
    "g_settings", 
    "init", 
    "nation_change_helpers"
  ]
}

### nation_change.CONFIG_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### nation_change.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### nation_change.NationChangeSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NationChangeSettings__readSettings", 
    "findVehicleGroup", 
    "getGroupById", 
    "iterGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### nation_change.NationChangeSettings._NationChangeSettings__readSettings

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings"
}

### nation_change.NationChangeSettings.findVehicleGroup

- Kind: method
- Signature: (self, vehicleTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings"
}

### nation_change.NationChangeSettings.getGroupById

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings"
}

### nation_change.NationChangeSettings.iterGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings"
}

### nation_change.PDATA_NATION_CHANGE_VEHICLE_DOSSIER_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### nation_change.UNDEFINED_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### nation_change.findVehicleNationGroupId

- Kind: function
- Signature: (vehicleTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.g_settings

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_NationChangeSettings__groupById", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "nation_change.NationChangeSettings.NationChangeSettings"
}

### nation_change.init

- Kind: function
- Signature: (settingsXml=scripts/item_defs/nation_change.xml)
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

- nation_change.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings._NationChangeSettings__readSettings (Runtime class dictionary)
- nation_change.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.findVehicleGroup (Runtime class dictionary)
- nation_change.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.getGroupById (Runtime class dictionary)
- nation_change.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.iterGroups (Runtime class dictionary)
- nation_change.NationChangeSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- nation_change — EXPOSES_RUNTIME_INSTANCE → nation_change.NationChangeSettings.NationChangeSettings (Instance found in module global namespace)
- nation_change — IMPORTS → nation_change.nation_change_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 7 relationships.
