# gui.Scaleform.genConsts.QUESTSPROGRESS runtime API

- Module: gui.Scaleform.genConsts.QUESTSPROGRESS
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:42:43Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.genConsts.QUESTSPROGRESS

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOG_WARNING", 
    "QUESTSPROGRESS"
  ]
}

### gui.Scaleform.genConsts.QUESTSPROGRESS.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "C_183X63_OPERATION_1", 
    "C_183X63_OPERATION_10", 
    "C_183X63_OPERATION_11", 
    "C_183X63_OPERATION_2", 
    "C_183X63_OPERATION_3", 
    "C_183X63_OPERATION_4", 
    "C_183X63_OPERATION_5", 
    "C_183X63_OPERATION_6", 
    "C_183X63_OPERATION_7", 
    "C_183X63_OPERATION_8", 
    "C_183X63_OPERATION_9", 
    "C_183X63_OPERATION_ENUM", 
    "DONE", 
    "FAILED", 
    "IN_PROGRESS", 
    "LOCKED", 
    "ORANGE_AT_SPG", 
    "ORANGE_ENUM", 
    "ORANGE_HEAVY_TANK", 
    "ORANGE_LIGHT_TANK", 
    "ORANGE_MEDIUM_TANK", 
    "ORANGE_SPG", 
    "QP_DOT", 
    "QUEST_DONE", 
    "QUEST_DONE_PERFECTLY", 
    "QUEST_IN_PROGRESS", 
    "QUEST_NOT_AVAILABLE", 
    "QUEST_ON_PAUSE", 
    "SILVER_AT_SPG", 
    "SILVER_ENUM", 
    "SILVER_HEAVY_TANK", 
    "SILVER_LIGHT_TANK", 
    "SILVER_MEDIUM_TANK", 
    "SILVER_SPG", 
    "WARNING", 
    "getOperationTrackingIcon", 
    "getQPOrangeVehicleType", 
    "getQPSilverVehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getOperationTrackingIcon

- Kind: method
- Signature: (cls, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/genConsts/QUESTSPROGRESS.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPOrangeVehicleType

- Kind: method
- Signature: (cls, vType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/genConsts/QUESTSPROGRESS.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPSilverVehicleType

- Kind: method
- Signature: (cls, vType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/genConsts/QUESTSPROGRESS.py", 
    "first_line": 73, 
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

- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS — DECLARES_METHOD → gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getOperationTrackingIcon (Runtime class dictionary)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS — DECLARES_METHOD → gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPOrangeVehicleType (Runtime class dictionary)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS — DECLARES_METHOD → gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPSilverVehicleType (Runtime class dictionary)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:42:43Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
