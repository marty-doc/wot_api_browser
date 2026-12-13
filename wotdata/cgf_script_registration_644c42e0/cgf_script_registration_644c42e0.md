# cgf_script.registration runtime API

- Module: cgf_script.registration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:31Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### cgf_script.registration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "defaultRegistrator", 
    "g_propertyIndex", 
    "registerComponent", 
    "registerModule", 
    "registerReplicableComponent", 
    "sys", 
    "viewitems"
  ]
}

### cgf_script.registration.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_script.registration.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_script.registration.ComponentProperty"
}

### cgf_script.registration.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_script.registration.ComponentProperty"
}

### cgf_script.registration.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_script.registration.ComponentProperty"
}

### cgf_script.registration.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_script.registration.ComponentProperty"
}

### cgf_script.registration.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_script.registration.ComponentProperty"
}

### cgf_script.registration.bonusCapsPredicate

- Kind: function
- Signature: (caps, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_script.registration.defaultRegistrator

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_script.registration.g_propertyIndex

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_script.registration.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_script.registration.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_script.registration.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_script.registration.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_script.registration.ComponentProperty — DECLARES_METHOD → cgf_script.registration.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_script.registration.ComponentProperty — DECLARES_PROPERTY → cgf_script.registration.ComponentProperty.index (Runtime property descriptor)
- cgf_script.registration.ComponentProperty — DECLARES_PROPERTY → cgf_script.registration.ComponentProperty.metadata (Runtime property descriptor)
- cgf_script.registration.ComponentProperty — DECLARES_PROPERTY → cgf_script.registration.ComponentProperty.name (Runtime property descriptor)
- cgf_script.registration.ComponentProperty — DECLARES_PROPERTY → cgf_script.registration.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_script.registration.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_script.registration — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_script.registration — IMPORTS → CGF (Runtime module namespace reference)
- cgf_script.registration — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:31Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 9 relationships.
