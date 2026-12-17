# gui.referral_program runtime API

- Module: gui.referral_program
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:26Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.referral_program

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "REFERRAL_PROGRAM_SOUNDS", 
    "SystemMessages", 
    "URLMacros", 
    "absolute_import", 
    "adisp_process", 
    "event_dispatcher", 
    "helpers", 
    "showGetVehiclePage", 
    "showInventoryMsg", 
    "showReferralProgramWindow"
  ]
}

### gui.referral_program.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.referral_program.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.REFERRAL_PROGRAM_SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RECRUITER_AWARD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.referral_program.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.referral_program.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.URLMacros", 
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

### gui.referral_program.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.referral_program.URLMacros", 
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

### gui.referral_program.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.referral_program.showGetVehiclePage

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.referral_program.showInventoryMsg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msg", 
      "item", 
      "msgType"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.referral_program.showReferralProgramWindow

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1331, 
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

- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — DECLARES_METHOD → gui.referral_program.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.referral_program.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.referral_program.REFERRAL_PROGRAM_SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.referral_program.URLMacros — DECLARES_METHOD → gui.referral_program.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.referral_program.URLMacros — DECLARES_METHOD → gui.referral_program.URLMacros._replace (Runtime class dictionary)
- gui.referral_program.URLMacros — DECLARES_METHOD → gui.referral_program.URLMacros.clear (Runtime class dictionary)
- gui.referral_program.URLMacros — DECLARES_METHOD → gui.referral_program.URLMacros.hasMarcos (Runtime class dictionary)
- gui.referral_program.URLMacros — DECLARES_METHOD → gui.referral_program.URLMacros.parse (Runtime class dictionary)
- gui.referral_program.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.referral_program — IMPORTS → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers (Runtime module namespace reference)
- gui.referral_program — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.referral_program — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:26Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 17 relationships.
