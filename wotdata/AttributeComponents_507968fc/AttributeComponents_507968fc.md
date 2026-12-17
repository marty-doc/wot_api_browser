# AttributeComponents runtime API

- Module: AttributeComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:38Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### AttributeComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Attribute", 
    "AttributeModifier", 
    "AttributeModifiersComponent", 
    "AttributeStorageComponent", 
    "AttributesMap", 
    "LimitAttributeModifier", 
    "LimitAttributeModifierVector", 
    "ModifierType", 
    "ModifiersVector", 
    "collectFactors"
  ]
}

### AttributeComponents.Attribute

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "name", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.Attribute.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.Attribute"
}

### AttributeComponents.Attribute.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.Attribute"
}

### AttributeComponents.AttributeModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "name", 
    "type", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.AttributeModifier.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.AttributeModifier"
}

### AttributeComponents.AttributeModifier.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.AttributeModifier"
}

### AttributeComponents.AttributeModifier.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.AttributeModifier"
}

### AttributeComponents.AttributeModifiersComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "modifiers"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### AttributeComponents.AttributeModifiersComponent.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AttributeComponents.AttributeModifiersComponent"
}

### AttributeComponents.AttributeStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addModifiersChangeReaction", 
    "attributes", 
    "removeModifiersChangeReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### AttributeComponents.AttributeStorageComponent.addModifiersChangeReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addModifiersChangeReaction(self: AttributeComponents.AttributeStorageComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "AttributeComponents.AttributeStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addModifiersChangeReaction(self: AttributeComponents.AttributeStorageComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.AttributeStorageComponent.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.AttributeStorageComponent"
}

### AttributeComponents.AttributeStorageComponent.removeModifiersChangeReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeModifiersChangeReaction(self: AttributeComponents.AttributeStorageComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AttributeComponents.AttributeStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeModifiersChangeReaction(self: AttributeComponents.AttributeStorageComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.AttributesMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "items"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.AttributesMap.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: AttributeComponents.AttributesMap) -> iterator


Attributes JSON:
{
  "owner_class": "AttributeComponents.AttributesMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: AttributeComponents.AttributesMap) -> iterator\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "maxLimit", 
    "minLimit", 
    "name", 
    "useMaxLimit", 
    "useMinLimit"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.LimitAttributeModifier.maxLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.LimitAttributeModifier"
}

### AttributeComponents.LimitAttributeModifier.minLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.LimitAttributeModifier"
}

### AttributeComponents.LimitAttributeModifier.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.LimitAttributeModifier"
}

### AttributeComponents.LimitAttributeModifier.useMaxLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.LimitAttributeModifier"
}

### AttributeComponents.LimitAttributeModifier.useMinLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.LimitAttributeModifier"
}

### AttributeComponents.LimitAttributeModifierVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "append", 
    "clear", 
    "count", 
    "extend", 
    "insert", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.LimitAttributeModifierVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: AttributeComponents.LimitAttributeModifierVector) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: AttributeComponents.LimitAttributeModifierVector) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: AttributeComponents.LimitAttributeModifierVector, L: AttributeComponents.LimitAttributeModifierVector) -> None

Extend the list by appending all the items in the given list

2. extend(self: AttributeComponents.LimitAttributeModifierVector, L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: AttributeComponents.LimitAttributeModifierVector, L: AttributeComponents.LimitAttributeModifierVector) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: AttributeComponents.LimitAttributeModifierVector, L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: AttributeComponents.LimitAttributeModifierVector, i: int, x: AttributeComponents.LimitAttributeModifier) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: AttributeComponents.LimitAttributeModifierVector, i: int, x: AttributeComponents.LimitAttributeModifier) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: AttributeComponents.LimitAttributeModifierVector) -> AttributeComponents.LimitAttributeModifier

Remove and return the last item

2. pop(self: AttributeComponents.LimitAttributeModifierVector, i: int) -> AttributeComponents.LimitAttributeModifier

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: AttributeComponents.LimitAttributeModifierVector) -> AttributeComponents.LimitAttributeModifier\n\nRemove and return the last item\n\n2. pop(self: AttributeComponents.LimitAttributeModifierVector, i: int) -> AttributeComponents.LimitAttributeModifier\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.LimitAttributeModifierVector.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "AttributeComponents.LimitAttributeModifierVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: AttributeComponents.LimitAttributeModifierVector, x: AttributeComponents.LimitAttributeModifier) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifierType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Multiply

  Override

  Add

  Set

  SumMultiply

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Add", 
    "Multiply", 
    "Override", 
    "Set", 
    "SumMultiply", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.ModifierType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttributeComponents.ModifierType"
}

### AttributeComponents.ModifiersVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "append", 
    "clear", 
    "count", 
    "extend", 
    "insert", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AttributeComponents.ModifiersVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: AttributeComponents.ModifiersVector) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: AttributeComponents.ModifiersVector) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: AttributeComponents.ModifiersVector, L: AttributeComponents.ModifiersVector) -> None

Extend the list by appending all the items in the given list

2. extend(self: AttributeComponents.ModifiersVector, L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: AttributeComponents.ModifiersVector, L: AttributeComponents.ModifiersVector) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: AttributeComponents.ModifiersVector, L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: AttributeComponents.ModifiersVector, i: int, x: AttributeComponents.AttributeModifier) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: AttributeComponents.ModifiersVector, i: int, x: AttributeComponents.AttributeModifier) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: AttributeComponents.ModifiersVector) -> AttributeComponents.AttributeModifier

Remove and return the last item

2. pop(self: AttributeComponents.ModifiersVector, i: int) -> AttributeComponents.AttributeModifier

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: AttributeComponents.ModifiersVector) -> AttributeComponents.AttributeModifier\n\nRemove and return the last item\n\n2. pop(self: AttributeComponents.ModifiersVector, i: int) -> AttributeComponents.AttributeModifier\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.ModifiersVector.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "AttributeComponents.ModifiersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: AttributeComponents.ModifiersVector, x: AttributeComponents.AttributeModifier) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### AttributeComponents.collectFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

collectFactors(gameObject: cgf::GameObject, factors: BW::ScriptDict) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "collectFactors(gameObject: cgf::GameObject, factors: BW::ScriptDict) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AttributeComponents.AttributeModifiersComponent — DECLARES_PROPERTY → AttributeComponents.AttributeModifiersComponent.modifiers (Runtime property descriptor)
- AttributeComponents.AttributeModifiersComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AttributeComponents.AttributeModifier — DECLARES_PROPERTY → AttributeComponents.AttributeModifier.name (Runtime property descriptor)
- AttributeComponents.AttributeModifier — DECLARES_PROPERTY → AttributeComponents.AttributeModifier.type (Runtime property descriptor)
- AttributeComponents.AttributeModifier — DECLARES_PROPERTY → AttributeComponents.AttributeModifier.value (Runtime property descriptor)
- AttributeComponents.AttributeModifier — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.AttributeStorageComponent — DECLARES_METHOD → AttributeComponents.AttributeStorageComponent.addModifiersChangeReaction (Runtime class dictionary)
- AttributeComponents.AttributeStorageComponent — DECLARES_METHOD → AttributeComponents.AttributeStorageComponent.removeModifiersChangeReaction (Runtime class dictionary)
- AttributeComponents.AttributeStorageComponent — DECLARES_PROPERTY → AttributeComponents.AttributeStorageComponent.attributes (Runtime property descriptor)
- AttributeComponents.AttributeStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- AttributeComponents.AttributesMap — DECLARES_METHOD → AttributeComponents.AttributesMap.items (Runtime class dictionary)
- AttributeComponents.AttributesMap — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.Attribute — DECLARES_PROPERTY → AttributeComponents.Attribute.name (Runtime property descriptor)
- AttributeComponents.Attribute — DECLARES_PROPERTY → AttributeComponents.Attribute.value (Runtime property descriptor)
- AttributeComponents.Attribute — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.append (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.clear (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.count (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.extend (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.insert (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.pop (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — DECLARES_METHOD → AttributeComponents.LimitAttributeModifierVector.remove (Runtime class dictionary)
- AttributeComponents.LimitAttributeModifierVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.LimitAttributeModifier — DECLARES_PROPERTY → AttributeComponents.LimitAttributeModifier.maxLimit (Runtime property descriptor)
- AttributeComponents.LimitAttributeModifier — DECLARES_PROPERTY → AttributeComponents.LimitAttributeModifier.minLimit (Runtime property descriptor)
- AttributeComponents.LimitAttributeModifier — DECLARES_PROPERTY → AttributeComponents.LimitAttributeModifier.name (Runtime property descriptor)
- AttributeComponents.LimitAttributeModifier — DECLARES_PROPERTY → AttributeComponents.LimitAttributeModifier.useMaxLimit (Runtime property descriptor)
- AttributeComponents.LimitAttributeModifier — DECLARES_PROPERTY → AttributeComponents.LimitAttributeModifier.useMinLimit (Runtime property descriptor)
- AttributeComponents.LimitAttributeModifier — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.ModifierType — DECLARES_PROPERTY → AttributeComponents.ModifierType.name (Runtime property descriptor)
- AttributeComponents.ModifierType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.append (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.clear (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.count (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.extend (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.insert (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.pop (Runtime class dictionary)
- AttributeComponents.ModifiersVector — DECLARES_METHOD → AttributeComponents.ModifiersVector.remove (Runtime class dictionary)
- AttributeComponents.ModifiersVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:38Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 39 relationships.
