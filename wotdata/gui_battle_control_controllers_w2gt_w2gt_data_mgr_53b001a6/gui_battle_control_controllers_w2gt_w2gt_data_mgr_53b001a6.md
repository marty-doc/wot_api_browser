# gui.battle_control.controllers.w2gt.w2gt_data_mgr runtime API

- Module: gui.battle_control.controllers.w2gt.w2gt_data_mgr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:47Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.w2gt.w2gt_data_mgr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "W2GTDataMgr", 
    "W2gtProgress", 
    "_BattleZone", 
    "_ZONE_TYPE_MAP", 
    "_ZoneTags", 
    "absolute_import", 
    "namedtuple", 
    "typing"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2GTDataMgr__readData", 
    "_W2GTDataMgr__readZones", 
    "config", 
    "destroy", 
    "init", 
    "progress", 
    "zones"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr._W2GTDataMgr__readData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr._W2GTDataMgr__readZones

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.init

- Kind: method
- Signature: (self, data, progress, w2gtConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "progress", 
      "w2gtConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.zones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "isCapable", 
    "replace"
  ], 
  "bases": [
    "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.isCapable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.replace

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readTags", 
    "area2D", 
    "center2D", 
    "zoneID", 
    "zoneType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone._readTags

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/w2gt/w2gt_data_mgr.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.area2D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.center2D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.zoneID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.zoneType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone"
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr._ZoneTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "AMBUSH", 
    "ARTILLERY", 
    "BRAWLING", 
    "RECON", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.w2gt.w2gt_data_mgr.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr._W2GTDataMgr__readData (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr._W2GTDataMgr__readZones (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.init (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.config (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.progress (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr.zones (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2GTDataMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.asDict (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.replace (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress.isCapable (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress — INHERITS → gui.battle_control.controllers.w2gt.w2gt_data_mgr.W2gtProgress (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — DECLARES_METHOD → gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone._readTags (Runtime class dictionary)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.area2D (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.center2D (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.zoneID (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — DECLARES_PROPERTY → gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone.zoneType (Runtime property descriptor)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._BattleZone — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr._ZoneTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.w2gt.w2gt_data_mgr — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:47Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
