# fun_random.gui.prb_control.entities.pre_queue.permissions runtime API

- Module: fun_random.gui.prb_control.entities.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:07Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.entities.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunRandomPermissions", 
    "FunSubModesWatcher", 
    "PreQueuePermissions", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions.canCreateSquad

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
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

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/permissions.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/permissions.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.pre_queue.permissions.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions.canCreateSquad (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:07Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
