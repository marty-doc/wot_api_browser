# one_time_gift_common.one_time_gift_branches_config runtime API

- Module: one_time_gift_common.one_time_gift_branches_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### one_time_gift_common.one_time_gift_branches_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BRANCHES", 
    "BranchListType", 
    "OTG_BRANCHES_CONFIG_PATH", 
    "ResMgr", 
    "SoftException", 
    "_readConfig", 
    "absolute_import", 
    "g_oneTimeGiftBranchesCfg", 
    "getOneTimeGiftBranchesCfg", 
    "getVehicleType", 
    "loadOneTimeGiftBranchesCfg", 
    "makeVehicleTypeCompDescrByName", 
    "parseBranch", 
    "readOneTimeGiftBranchesConfig", 
    "typing"
  ]
}

### one_time_gift_common.one_time_gift_branches_config.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift_common.one_time_gift_branches_config.OTG_BRANCHES_CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_branches_config.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### one_time_gift_common.one_time_gift_branches_config._readConfig

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.getOneTimeGiftBranchesCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.loadOneTimeGiftBranchesCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.makeVehicleTypeCompDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.parseBranch

- Kind: function
- Signature: (branchSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift_common.one_time_gift_branches_config.readOneTimeGiftBranchesConfig

- Kind: function
- Signature: ()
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

- one_time_gift_common.one_time_gift_branches_config.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_branches_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- one_time_gift_common.one_time_gift_branches_config — IMPORTS → ResMgr (Runtime module namespace reference)
- one_time_gift_common.one_time_gift_branches_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
