# VehicleComponents runtime API

- Module: VehicleComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:28Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### VehicleComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AreaVehiclesPrefabsSpawnerComponent", 
    "VehicleDamageResist", 
    "VehicleDamageResistsComponent", 
    "VehicleDamageResistsVector", 
    "VehicleLimitAttributeComponent", 
    "VehiclePrefabParameters", 
    "VehiclePrefabParametersVector", 
    "VehiclePrefabsFilter", 
    "VehiclePrefabsFilterVector", 
    "VehiclePrefabsSpawner"
  ]
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ANY", 
    "OTHER", 
    "OWN", 
    "TeamFilters", 
    "excludeSelf", 
    "isSpawnOnEnemies", 
    "isSpawnOnTeammates", 
    "maxCount", 
    "radius", 
    "standardSpawner", 
    "teamFilter", 
    "transform", 
    "uniqueSpawner", 
    "useStandardSpawner", 
    "useUniqueSpawner"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.excludeSelf

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.isSpawnOnEnemies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isSpawnOnEnemies(self: VehicleComponents.AreaVehiclesPrefabsSpawnerComponent) -> bool


Attributes JSON:
{
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isSpawnOnEnemies(self: VehicleComponents.AreaVehiclesPrefabsSpawnerComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.isSpawnOnTeammates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isSpawnOnTeammates(self: VehicleComponents.AreaVehiclesPrefabsSpawnerComponent) -> bool


Attributes JSON:
{
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isSpawnOnTeammates(self: VehicleComponents.AreaVehiclesPrefabsSpawnerComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.maxCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.radius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.standardSpawner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.teamFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.uniqueSpawner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.useStandardSpawner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.useUniqueSpawner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.AreaVehiclesPrefabsSpawnerComponent"
}

### VehicleComponents.VehicleDamageResist

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "attackReason", 
    "target", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehicleDamageResist.attackReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComponents.VehicleDamageResist"
}

### VehicleComponents.VehicleDamageResist.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComponents.VehicleDamageResist"
}

### VehicleComponents.VehicleDamageResist.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComponents.VehicleDamageResist"
}

### VehicleComponents.VehicleDamageResistsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "resistReason", 
    "resists"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### VehicleComponents.VehicleDamageResistsComponent.resistReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehicleDamageResistsComponent"
}

### VehicleComponents.VehicleDamageResistsComponent.resists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehicleDamageResistsComponent"
}

### VehicleComponents.VehicleDamageResistsVector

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

### VehicleComponents.VehicleDamageResistsVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: VehicleComponents.VehicleDamageResistsVector) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: VehicleComponents.VehicleDamageResistsVector) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: VehicleComponents.VehicleDamageResistsVector, L: VehicleComponents.VehicleDamageResistsVector) -> None

Extend the list by appending all the items in the given list

2. extend(self: VehicleComponents.VehicleDamageResistsVector, L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: VehicleComponents.VehicleDamageResistsVector, L: VehicleComponents.VehicleDamageResistsVector) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: VehicleComponents.VehicleDamageResistsVector, L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: VehicleComponents.VehicleDamageResistsVector, i: int, x: VehicleComponents.VehicleDamageResist) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: VehicleComponents.VehicleDamageResistsVector, i: int, x: VehicleComponents.VehicleDamageResist) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: VehicleComponents.VehicleDamageResistsVector) -> VehicleComponents.VehicleDamageResist

Remove and return the last item

2. pop(self: VehicleComponents.VehicleDamageResistsVector, i: int) -> VehicleComponents.VehicleDamageResist

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: VehicleComponents.VehicleDamageResistsVector) -> VehicleComponents.VehicleDamageResist\n\nRemove and return the last item\n\n2. pop(self: VehicleComponents.VehicleDamageResistsVector, i: int) -> VehicleComponents.VehicleDamageResist\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleDamageResistsVector.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehicleDamageResistsVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: VehicleComponents.VehicleDamageResistsVector, x: VehicleComponents.VehicleDamageResist) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehicleLimitAttributeComponent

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

### VehicleComponents.VehicleLimitAttributeComponent.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehicleLimitAttributeComponent"
}

### VehicleComponents.VehiclePrefabParameters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "path"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehiclePrefabParameters.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehiclePrefabParameters"
}

### VehicleComponents.VehiclePrefabParametersVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "append", 
    "clear", 
    "extend", 
    "insert", 
    "pop"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehiclePrefabParametersVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: List[BW::VehiclePrefabParameters], x: BW::VehiclePrefabParameters) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabParametersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: List[BW::VehiclePrefabParameters], x: BW::VehiclePrefabParameters) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabParametersVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: List[BW::VehiclePrefabParameters]) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabParametersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: List[BW::VehiclePrefabParameters]) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabParametersVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[BW::VehiclePrefabParameters], L: List[BW::VehiclePrefabParameters]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[BW::VehiclePrefabParameters], L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabParametersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: List[BW::VehiclePrefabParameters], L: List[BW::VehiclePrefabParameters]) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: List[BW::VehiclePrefabParameters], L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabParametersVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: List[BW::VehiclePrefabParameters], i: int, x: BW::VehiclePrefabParameters) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabParametersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: List[BW::VehiclePrefabParameters], i: int, x: BW::VehiclePrefabParameters) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabParametersVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[BW::VehiclePrefabParameters]) -> BW::VehiclePrefabParameters

Remove and return the last item

2. pop(self: List[BW::VehiclePrefabParameters], i: int) -> BW::VehiclePrefabParameters

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabParametersVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: List[BW::VehiclePrefabParameters]) -> BW::VehiclePrefabParameters\n\nRemove and return the last item\n\n2. pop(self: List[BW::VehiclePrefabParameters], i: int) -> BW::VehiclePrefabParameters\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "name", 
    "prefabs"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehiclePrefabsFilter.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehiclePrefabsFilter"
}

### VehicleComponents.VehiclePrefabsFilter.prefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehiclePrefabsFilter"
}

### VehicleComponents.VehiclePrefabsFilterVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "append", 
    "clear", 
    "extend", 
    "insert", 
    "pop"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehiclePrefabsFilterVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: List[BW::VehiclePrefabsFilter], x: BW::VehiclePrefabsFilter) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabsFilterVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: List[BW::VehiclePrefabsFilter], x: BW::VehiclePrefabsFilter) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsFilterVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: List[BW::VehiclePrefabsFilter]) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabsFilterVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: List[BW::VehiclePrefabsFilter]) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsFilterVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[BW::VehiclePrefabsFilter], L: List[BW::VehiclePrefabsFilter]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[BW::VehiclePrefabsFilter], L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabsFilterVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: List[BW::VehiclePrefabsFilter], L: List[BW::VehiclePrefabsFilter]) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: List[BW::VehiclePrefabsFilter], L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsFilterVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: List[BW::VehiclePrefabsFilter], i: int, x: BW::VehiclePrefabsFilter) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabsFilterVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: List[BW::VehiclePrefabsFilter], i: int, x: BW::VehiclePrefabsFilter) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsFilterVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[BW::VehiclePrefabsFilter]) -> BW::VehiclePrefabsFilter

Remove and return the last item

2. pop(self: List[BW::VehiclePrefabsFilter], i: int) -> BW::VehiclePrefabsFilter

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "VehicleComponents.VehiclePrefabsFilterVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: List[BW::VehiclePrefabsFilter]) -> BW::VehiclePrefabsFilter\n\nRemove and return the last item\n\n2. pop(self: List[BW::VehiclePrefabsFilter], i: int) -> BW::VehiclePrefabsFilter\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### VehicleComponents.VehiclePrefabsSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "defaultPrefabs", 
    "filters", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### VehicleComponents.VehiclePrefabsSpawner.defaultPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehiclePrefabsSpawner"
}

### VehicleComponents.VehiclePrefabsSpawner.filters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleComponents.VehiclePrefabsSpawner"
}

### VehicleComponents.VehiclePrefabsSpawner.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComponents.VehiclePrefabsSpawner"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_METHOD → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.isSpawnOnEnemies (Runtime class dictionary)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_METHOD → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.isSpawnOnTeammates (Runtime class dictionary)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.excludeSelf (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.maxCount (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.radius (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.standardSpawner (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.teamFilter (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.transform (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.uniqueSpawner (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.useStandardSpawner (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — DECLARES_PROPERTY → VehicleComponents.AreaVehiclesPrefabsSpawnerComponent.useUniqueSpawner (Runtime property descriptor)
- VehicleComponents.AreaVehiclesPrefabsSpawnerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- VehicleComponents.VehicleDamageResistsComponent — DECLARES_PROPERTY → VehicleComponents.VehicleDamageResistsComponent.resistReason (Runtime property descriptor)
- VehicleComponents.VehicleDamageResistsComponent — DECLARES_PROPERTY → VehicleComponents.VehicleDamageResistsComponent.resists (Runtime property descriptor)
- VehicleComponents.VehicleDamageResistsComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.append (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.clear (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.count (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.extend (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.insert (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.pop (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — DECLARES_METHOD → VehicleComponents.VehicleDamageResistsVector.remove (Runtime class dictionary)
- VehicleComponents.VehicleDamageResistsVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehicleDamageResist — DECLARES_PROPERTY → VehicleComponents.VehicleDamageResist.attackReason (Runtime property descriptor)
- VehicleComponents.VehicleDamageResist — DECLARES_PROPERTY → VehicleComponents.VehicleDamageResist.target (Runtime property descriptor)
- VehicleComponents.VehicleDamageResist — DECLARES_PROPERTY → VehicleComponents.VehicleDamageResist.value (Runtime property descriptor)
- VehicleComponents.VehicleDamageResist — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehicleLimitAttributeComponent — DECLARES_PROPERTY → VehicleComponents.VehicleLimitAttributeComponent.modifiers (Runtime property descriptor)
- VehicleComponents.VehicleLimitAttributeComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- VehicleComponents.VehiclePrefabParametersVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabParametersVector.append (Runtime class dictionary)
- VehicleComponents.VehiclePrefabParametersVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabParametersVector.clear (Runtime class dictionary)
- VehicleComponents.VehiclePrefabParametersVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabParametersVector.extend (Runtime class dictionary)
- VehicleComponents.VehiclePrefabParametersVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabParametersVector.insert (Runtime class dictionary)
- VehicleComponents.VehiclePrefabParametersVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabParametersVector.pop (Runtime class dictionary)
- VehicleComponents.VehiclePrefabParametersVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehiclePrefabParameters — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabParameters.path (Runtime property descriptor)
- VehicleComponents.VehiclePrefabParameters — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehiclePrefabsFilterVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabsFilterVector.append (Runtime class dictionary)
- VehicleComponents.VehiclePrefabsFilterVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabsFilterVector.clear (Runtime class dictionary)
- VehicleComponents.VehiclePrefabsFilterVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabsFilterVector.extend (Runtime class dictionary)
- VehicleComponents.VehiclePrefabsFilterVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabsFilterVector.insert (Runtime class dictionary)
- VehicleComponents.VehiclePrefabsFilterVector — DECLARES_METHOD → VehicleComponents.VehiclePrefabsFilterVector.pop (Runtime class dictionary)
- VehicleComponents.VehiclePrefabsFilterVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehiclePrefabsFilter — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabsFilter.name (Runtime property descriptor)
- VehicleComponents.VehiclePrefabsFilter — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabsFilter.prefabs (Runtime property descriptor)
- VehicleComponents.VehiclePrefabsFilter — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleComponents.VehiclePrefabsSpawner — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabsSpawner.defaultPrefabs (Runtime property descriptor)
- VehicleComponents.VehiclePrefabsSpawner — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabsSpawner.filters (Runtime property descriptor)
- VehicleComponents.VehiclePrefabsSpawner — DECLARES_PROPERTY → VehicleComponents.VehiclePrefabsSpawner.name (Runtime property descriptor)
- VehicleComponents.VehiclePrefabsSpawner — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:28Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 50 relationships.
