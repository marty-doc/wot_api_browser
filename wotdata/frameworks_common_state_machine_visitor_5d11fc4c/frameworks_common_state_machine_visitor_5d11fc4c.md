# frameworks_common.state_machine.visitor runtime API

- Module: frameworks_common.state_machine.visitor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:59Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.visitor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseTransition", 
    "Node", 
    "NodeError", 
    "absolute_import", 
    "getAncestors", 
    "getDescendantIndex", 
    "getEffectiveTargetStates", 
    "getLCA", 
    "getTransitionDomain", 
    "isDescendantOf", 
    "typing"
  ]
}

### frameworks_common.state_machine.visitor.BaseTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BaseTransition__priority", 
    "_BaseTransition__targets", 
    "_BaseTransition__type", 
    "clear", 
    "execute", 
    "getPriority", 
    "getSource", 
    "getTargets", 
    "getType", 
    "setTarget"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### frameworks_common.state_machine.visitor.BaseTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.getTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.BaseTransition.setTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.BaseTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Node__children", 
    "_Node__counter", 
    "_Node__genID", 
    "_Node__id", 
    "_Node__parent", 
    "_addChild", 
    "_removeChild", 
    "addChild", 
    "clear", 
    "getChildByIndex", 
    "getChildren", 
    "getNodeID", 
    "getParent", 
    "removeChild", 
    "visitInOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.visitor.Node._Node__genID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node._addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node._removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.getChildByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.getChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.getNodeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.Node.visitInOrder

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.visitor.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.NodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.visitor.getAncestors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "node", 
      "upper"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.getDescendantIndex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "node", 
      "ancestor", 
      "filter_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.getEffectiveTargetStates

- Kind: function
- Signature: (transition, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "transition", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.getLCA

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nodes", 
      "upper"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.getTransitionDomain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "transition", 
      "history", 
      "upper"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.visitor.isDescendantOf

- Kind: function
- Signature: (node, ancestor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "node", 
      "ancestor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 46, 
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

- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.visitor.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.visitor.BaseTransition — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.visitor.NodeError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — DECLARES_METHOD → frameworks_common.state_machine.visitor.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.visitor.Node — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.visitor — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:59Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 22 relationships.
