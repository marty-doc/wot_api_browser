# resource_well.messenger runtime API

- Module: resource_well.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:01Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### resource_well.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ResourceWellNoVehiclesFormatter", 
    "ResourceWellRewardFormatter", 
    "_SM_TYPE", 
    "absolute_import", 
    "formatters", 
    "registerMessengerServerFormatter", 
    "registerResourceWellMessengerFormatter"
  ]
}

### resource_well.messenger.ResourceWellNoVehiclesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ResourceWellNoVehiclesFormatter__BUTTON_TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__R_MESSAGES", 
    "_ResourceWellNoVehiclesFormatter__TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### resource_well.messenger.ResourceWellNoVehiclesFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.ResourceWellNoVehiclesFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.messenger.ResourceWellRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResourceWellRewardFormatter__R_MESSAGES", 
    "_ResourceWellRewardFormatter__TEMPLATE", 
    "_ResourceWellRewardFormatter__getAdditionalMessage", 
    "_ResourceWellRewardFormatter__getMainMessage", 
    "_ResourceWellRewardFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage

- Kind: method
- Signature: (self, rewardID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/formatters/service_channel.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage

- Kind: method
- Signature: (self, rewardID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/formatters/service_channel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.ResourceWellRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.messenger.registerMessengerServerFormatter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msgType", 
      "formatter", 
      "replace"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.registerResourceWellMessengerFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/__init__.py", 
    "first_line": 10, 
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

- resource_well.messenger.ResourceWellNoVehiclesFormatter — DECLARES_METHOD → resource_well.messenger.ResourceWellNoVehiclesFormatter.format (Runtime class dictionary)
- resource_well.messenger.ResourceWellNoVehiclesFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.ResourceWellRewardFormatter.format (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger — IMPORTS → resource_well.messenger.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:01Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
