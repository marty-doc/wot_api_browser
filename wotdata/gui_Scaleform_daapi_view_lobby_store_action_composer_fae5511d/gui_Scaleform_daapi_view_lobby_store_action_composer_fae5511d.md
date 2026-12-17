# gui.Scaleform.daapi.view.lobby.store.action_composer runtime API

- Module: gui.Scaleform.daapi.view.lobby.store.action_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:06Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.store.action_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionComposer", 
    "ComposedActionsCollection", 
    "CompositionRule", 
    "DropSkillsActionsCollection", 
    "DropSkillsRule", 
    "EquipmentActionsCollection", 
    "EquipmentRule", 
    "LOG_WARNING", 
    "PremiumActionsCollection", 
    "PremiumRule", 
    "ShellActionsCollection", 
    "ShellsRule", 
    "SimpleMixCollection", 
    "TankmenActionsCollection", 
    "TankmenRule", 
    "absolute_import", 
    "findFirst", 
    "first", 
    "lmap", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ActionComposer__composeCollections", 
    "_ActionComposer__compositionRules", 
    "add", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer._ActionComposer__composeCollections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.add

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.getActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "add", 
    "compose"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.add

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.compose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "applicableTo", 
    "canAdd", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.applicableTo

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.canAdd

- Kind: method
- Signature: (collection, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collection", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.getType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.LOG_WARNING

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

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_groupMarkers", 
    "_localizationKey", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection.compose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ShellActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_buildCompositionName", 
    "_canCompose", 
    "_cmpActions", 
    "_composeActions", 
    "_findBetter", 
    "_groupMarkers", 
    "_localizationKey", 
    "_separateActions", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._buildCompositionName

- Kind: method
- Signature: (self, compositionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compositionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._canCompose

- Kind: method
- Signature: (self, action1, action2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action1", 
      "action2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._cmpActions

- Kind: method
- Signature: (action1, action2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "action1", 
      "action2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._composeActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actions", 
      "compositionKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "mixed"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._findBetter

- Kind: method
- Signature: (cls, actionsGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "actionsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._separateActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection.compose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer._ActionComposer__composeCollections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.applicableTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.canAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsActionsCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentActionsCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ShellActionsCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._buildCompositionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._canCompose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._cmpActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._composeActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._findBetter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._separateActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenActionsCollection — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule — INHERITS → gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:06Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 30 relationships.
