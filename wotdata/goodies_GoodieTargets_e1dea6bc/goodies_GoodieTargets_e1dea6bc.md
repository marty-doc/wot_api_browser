# goodies.GoodieTargets runtime API

- Module: goodies.GoodieTargets
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:50Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### goodies.GoodieTargets

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BuyGoldTankmen", 
    "BuyPet", 
    "BuyPremiumAccount", 
    "BuySlot", 
    "BuyVehicle", 
    "DemountOptionalDevice", 
    "DropSkill", 
    "EpicMeta", 
    "EpicPostBattle", 
    "GoodieTarget", 
    "GoodieTargetAvatar", 
    "GoodieTargetType", 
    "GoodieTargetVehicle", 
    "HangarTarget", 
    "PostBattle", 
    "TypeVar", 
    "XpTransfer", 
    "absolute_import"
  ]
}

### goodies.GoodieTargets.BuyGoldTankmen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.GoodieTargets.BuyPet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.GoodieTargets.BuyPremiumAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.GoodieTargets.BuySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.GoodieTargets.BuyVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.GoodieTargets.DemountOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.GoodieTargets.DropSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.GoodieTargets.EpicMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetAvatar"
  ]
}

### goodies.GoodieTargets.EpicPostBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.PostBattle"
  ]
}

### goodies.GoodieTargets.GoodieTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "limit", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.GoodieTargets.GoodieTarget.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieTargets.GoodieTarget"
}

### goodies.GoodieTargets.GoodieTarget.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieTargets.GoodieTarget"
}

### goodies.GoodieTargets.GoodieTargetAvatar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.GoodieTargets.GoodieTargetVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.GoodieTargets.HangarTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.GoodieTargets.PostBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetVehicle"
  ]
}

### goodies.GoodieTargets.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### goodies.GoodieTargets.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieTargets.TypeVar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieTargets.XpTransfer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- goodies.GoodieTargets.BuyGoldTankmen — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyPet — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyPremiumAccount — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuySlot — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyVehicle — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.DemountOptionalDevice — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.DropSkill — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.EpicMeta — INHERITS → goodies.GoodieTargets.GoodieTargetAvatar (Runtime class __bases__)
- goodies.GoodieTargets.EpicPostBattle — INHERITS → goodies.GoodieTargets.PostBattle (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTargetAvatar — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTargetVehicle — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTarget — DECLARES_PROPERTY → goodies.GoodieTargets.GoodieTarget.limit (Runtime property descriptor)
- goodies.GoodieTargets.GoodieTarget — DECLARES_PROPERTY → goodies.GoodieTargets.GoodieTarget.targetID (Runtime property descriptor)
- goodies.GoodieTargets.GoodieTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieTargets.HangarTarget — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.PostBattle — INHERITS → goodies.GoodieTargets.GoodieTargetVehicle (Runtime class __bases__)
- goodies.GoodieTargets.TypeVar — DECLARES_METHOD → goodies.GoodieTargets.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieTargets.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)
- goodies.GoodieTargets.XpTransfer — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:50Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
