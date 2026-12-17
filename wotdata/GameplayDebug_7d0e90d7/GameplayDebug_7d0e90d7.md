# GameplayDebug runtime API

- Module: GameplayDebug
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:44Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### GameplayDebug

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DebugTextComponent"
  ]
}

### GameplayDebug.DebugTextComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addFrameText", 
    "setText"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GameplayDebug.DebugTextComponent.addFrameText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFrameText(self: GameplayDebug.DebugTextComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GameplayDebug.DebugTextComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFrameText(self: GameplayDebug.DebugTextComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GameplayDebug.DebugTextComponent.setText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setText(self: GameplayDebug.DebugTextComponent, arg0: unicode, arg1: Vector3, arg2: Vector4) -> None


Attributes JSON:
{
  "owner_class": "GameplayDebug.DebugTextComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setText(self: GameplayDebug.DebugTextComponent, arg0: unicode, arg1: Vector3, arg2: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GameplayDebug.DebugTextComponent — DECLARES_METHOD → GameplayDebug.DebugTextComponent.addFrameText (Runtime class dictionary)
- GameplayDebug.DebugTextComponent — DECLARES_METHOD → GameplayDebug.DebugTextComponent.setText (Runtime class dictionary)
- GameplayDebug.DebugTextComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:44Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
