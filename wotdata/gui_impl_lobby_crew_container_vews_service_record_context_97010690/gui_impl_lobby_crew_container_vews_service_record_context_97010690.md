# gui.impl.lobby.crew.container_vews.service_record.context runtime API

- Module: gui.impl.lobby.crew.container_vews.service_record.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:46Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.service_record.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "ServiceRecordViewContext"
  ]
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getRetrainPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.retrainPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanNativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.voiceoverParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_dossier", 
    "dossier", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.dossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext"
}

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/service_record/context.py", 
    "first_line": 20, 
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

- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.dossier (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:46Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
