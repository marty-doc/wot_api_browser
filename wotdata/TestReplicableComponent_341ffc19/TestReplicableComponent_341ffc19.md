# TestReplicableComponent runtime API

- Module: TestReplicableComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:37Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### TestReplicableComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "DisplayReplicableValuesSystem", 
    "Event", 
    "GameplayDebug", 
    "GenericComponents", 
    "ReplicableDynamicScriptComponent", 
    "TestReplicableComponent", 
    "TestReplicableComponentDescriptor", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

### TestReplicableComponent.DisplayReplicableValuesSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Reactions", 
    "ReplicableAdded", 
    "ReplicableIterate", 
    "_DisplayReplicableValuesSystem__onReplicationDone", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### TestReplicableComponent.DisplayReplicableValuesSystem._DisplayReplicableValuesSystem__onReplicationDone

- Kind: method
- Signature: (self, prev, new)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.DisplayReplicableValuesSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prev", 
      "new"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.DisplayReplicableValuesSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.DisplayReplicableValuesSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### TestReplicableComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### TestReplicableComponent.TestReplicableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "assetIndex", 
    "assets", 
    "replicableFloat", 
    "replicableInt", 
    "replicableString", 
    "replicableStringList", 
    "replicableVector3", 
    "set_replicableFloat", 
    "set_replicableInt", 
    "set_replicableString", 
    "set_replicableStringList", 
    "set_replicableVector3"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_demo.test_replicable.TestReplicableComponentDescriptor"
  ]
}

### TestReplicableComponent.TestReplicableComponent.set_replicableFloat

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.TestReplicableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.TestReplicableComponent.set_replicableInt

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.TestReplicableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.TestReplicableComponent.set_replicableString

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.TestReplicableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.TestReplicableComponent.set_replicableStringList

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.TestReplicableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.TestReplicableComponent.set_replicableVector3

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TestReplicableComponent.TestReplicableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TestReplicableComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TestReplicableComponent.TestReplicableComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "assetIndex", 
    "assets", 
    "category", 
    "editorTitle", 
    "replicableFloat", 
    "replicableInt", 
    "replicableString", 
    "replicableStringList", 
    "replicableVector3"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TestReplicableComponent.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 136, 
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

- TestReplicableComponent.DisplayReplicableValuesSystem — DECLARES_METHOD → TestReplicableComponent.DisplayReplicableValuesSystem._DisplayReplicableValuesSystem__onReplicationDone (Runtime class dictionary)
- TestReplicableComponent.DisplayReplicableValuesSystem — DECLARES_METHOD → TestReplicableComponent.DisplayReplicableValuesSystem.update (Runtime class dictionary)
- TestReplicableComponent.DisplayReplicableValuesSystem — INHERITS → CGF.System (Runtime class __bases__)
- TestReplicableComponent.Event — DECLARES_METHOD → TestReplicableComponent.Event.clear (Runtime class dictionary)
- TestReplicableComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- TestReplicableComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponent — DECLARES_METHOD → TestReplicableComponent.TestReplicableComponent.set_replicableFloat (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent — DECLARES_METHOD → TestReplicableComponent.TestReplicableComponent.set_replicableInt (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent — DECLARES_METHOD → TestReplicableComponent.TestReplicableComponent.set_replicableString (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent — DECLARES_METHOD → TestReplicableComponent.TestReplicableComponent.set_replicableStringList (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent — DECLARES_METHOD → TestReplicableComponent.TestReplicableComponent.set_replicableVector3 (Runtime class dictionary)
- TestReplicableComponent.TestReplicableComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TestReplicableComponent.TestReplicableComponent — INHERITS → cgf_demo.test_replicable.TestReplicableComponentDescriptor (Runtime class __bases__)
- TestReplicableComponent — IMPORTS → CGF (Runtime module namespace reference)
- TestReplicableComponent — IMPORTS → GameplayDebug (Runtime module namespace reference)
- TestReplicableComponent — IMPORTS → GenericComponents (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:37Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 17 relationships.
