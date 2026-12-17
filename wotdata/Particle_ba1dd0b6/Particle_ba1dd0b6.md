# Particle runtime API

- Module: Particle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:10Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### Particle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Actions", 
    "ParticleSystem", 
    "PyDirectParticleAttachment", 
    "PyParticleSystemAction"
  ]
}

### Particle.Actions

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

### Particle.Actions.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: Particle.Actions, x: ParticleSystemAction) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: Particle.Actions, x: ParticleSystemAction) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: Particle.Actions) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: Particle.Actions) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: Particle.Actions, x: ParticleSystemAction) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: Particle.Actions, x: ParticleSystemAction) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: Particle.Actions, L: Particle.Actions) -> None

Extend the list by appending all the items in the given list

2. extend(self: Particle.Actions, L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: Particle.Actions, L: Particle.Actions) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: Particle.Actions, L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: Particle.Actions, i: int, x: ParticleSystemAction) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: Particle.Actions, i: int, x: ParticleSystemAction) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: Particle.Actions) -> ParticleSystemAction

Remove and return the last item

2. pop(self: Particle.Actions, i: int) -> ParticleSystemAction

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: Particle.Actions) -> ParticleSystemAction\n\nRemove and return the last item\n\n2. pop(self: Particle.Actions, i: int) -> ParticleSystemAction\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### Particle.Actions.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: Particle.Actions, x: ParticleSystemAction) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "Particle.Actions", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: Particle.Actions, x: ParticleSystemAction) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "action", 
    "actions", 
    "addAction", 
    "capacity", 
    "clear", 
    "drawOrder", 
    "duration", 
    "explicitDirection", 
    "explicitPosition", 
    "fixedFrameRate", 
    "force", 
    "load", 
    "maxLod", 
    "removeAction", 
    "render", 
    "save", 
    "scale", 
    "size", 
    "update", 
    "windFactor"
  ], 
  "bases": [
    "BigWorld.PyAttachment"
  ]
}

### Particle.ParticleSystem.action

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

action(self: Particle.ParticleSystem, arg0: int) -> BW::PyParticleSystemAction


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "action(self: Particle.ParticleSystem, arg0: int) -> BW::PyParticleSystemAction\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.actions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.addAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addAction(self: Particle.ParticleSystem, arg0: BW::PyParticleSystemAction) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addAction(self: Particle.ParticleSystem, arg0: BW::PyParticleSystemAction) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.capacity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: Particle.ParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: Particle.ParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.drawOrder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.duration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

duration(self: Particle.ParticleSystem) -> float


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "duration(self: Particle.ParticleSystem) -> float\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.explicitDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.explicitPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.fixedFrameRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.force

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

force(self: Particle.ParticleSystem, num: Optional[int] = None) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "force(self: Particle.ParticleSystem, num: Optional[int] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: Particle.ParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: Particle.ParticleSystem, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.maxLod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.removeAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAction(self: Particle.ParticleSystem, arg0: Union[int, BW::PyParticleSystemAction]) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeAction(self: Particle.ParticleSystem, arg0: Union[int, BW::PyParticleSystemAction]) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.render

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

render(self: Particle.ParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "render(self: Particle.ParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: Particle.ParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: Particle.ParticleSystem, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.ParticleSystem.size

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

size(self: Particle.ParticleSystem) -> int


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "size(self: Particle.ParticleSystem) -> int\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: Particle.ParticleSystem, dTime: float = 0.029999999329447746) -> None


Attributes JSON:
{
  "owner_class": "Particle.ParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: Particle.ParticleSystem, dTime: float = 0.029999999329447746) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.ParticleSystem.windFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.ParticleSystem"
}

### Particle.PyDirectParticleAttachment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addSystem", 
    "applyModifiers", 
    "clear", 
    "clone", 
    "drawOrder", 
    "duration", 
    "force", 
    "forceKill", 
    "load", 
    "nSystems", 
    "particlesCount", 
    "removeAllSystems", 
    "removeSystem", 
    "render", 
    "save", 
    "scale", 
    "system", 
    "update"
  ], 
  "bases": [
    "BigWorld.PyAttachment"
  ]
}

### Particle.PyDirectParticleAttachment.addSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSystem(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSystem(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.applyModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyModifiers(self: Particle.PyDirectParticleAttachment, arg0: Dict[unicode, Union[bool, int]]) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyModifiers(self: Particle.PyDirectParticleAttachment, arg0: Dict[unicode, Union[bool, int]]) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clone(*args, **kwargs)
Overloaded function.

1. clone(self: Particle.PyDirectParticleAttachment) -> Particle.PyDirectParticleAttachment

2. clone(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clone(*args, **kwargs)\nOverloaded function.\n\n1. clone(self: Particle.PyDirectParticleAttachment) -> Particle.PyDirectParticleAttachment\n\n2. clone(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.drawOrder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.PyDirectParticleAttachment"
}

### Particle.PyDirectParticleAttachment.duration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

duration(self: Particle.PyDirectParticleAttachment) -> float


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "duration(self: Particle.PyDirectParticleAttachment) -> float\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.force

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

force(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "force(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.forceKill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceKill(self: Particle.PyDirectParticleAttachment) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceKill(self: Particle.PyDirectParticleAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.nSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

nSystems(self: Particle.PyDirectParticleAttachment) -> int


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "nSystems(self: Particle.PyDirectParticleAttachment) -> int\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.particlesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

particlesCount(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "particlesCount(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.removeAllSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAllSystems(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeAllSystems(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.removeSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeSystem(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeSystem(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.render

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

render(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "render(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.PyDirectParticleAttachment"
}

### Particle.PyDirectParticleAttachment.system

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

system(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "system(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyDirectParticleAttachment.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: object, *args, **kwargs) -> None


Attributes JSON:
{
  "owner_class": "Particle.PyDirectParticleAttachment", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: object, *args, **kwargs) -> None\n", 
    "kind": "native_callable"
  }
}

### Particle.PyParticleSystemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delay", 
    "minimumAge", 
    "typeID"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Particle.PyParticleSystemAction.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.PyParticleSystemAction"
}

### Particle.PyParticleSystemAction.minimumAge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Particle.PyParticleSystemAction"
}

### Particle.PyParticleSystemAction.typeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Particle.PyParticleSystemAction"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Particle.Actions — DECLARES_METHOD → Particle.Actions.append (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.clear (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.count (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.extend (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.insert (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.pop (Runtime class dictionary)
- Particle.Actions — DECLARES_METHOD → Particle.Actions.remove (Runtime class dictionary)
- Particle.Actions — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.action (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.addAction (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.clear (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.duration (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.force (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.load (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.removeAction (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.render (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.save (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.size (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_METHOD → Particle.ParticleSystem.update (Runtime class dictionary)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.actions (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.capacity (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.drawOrder (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.explicitDirection (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.explicitPosition (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.fixedFrameRate (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.maxLod (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.scale (Runtime property descriptor)
- Particle.ParticleSystem — DECLARES_PROPERTY → Particle.ParticleSystem.windFactor (Runtime property descriptor)
- Particle.ParticleSystem — INHERITS → BigWorld.PyAttachment (Runtime class __bases__)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.addSystem (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.applyModifiers (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.clear (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.clone (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.duration (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.force (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.forceKill (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.load (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.nSystems (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.particlesCount (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.removeAllSystems (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.removeSystem (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.render (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.save (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.system (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_METHOD → Particle.PyDirectParticleAttachment.update (Runtime class dictionary)
- Particle.PyDirectParticleAttachment — DECLARES_PROPERTY → Particle.PyDirectParticleAttachment.drawOrder (Runtime property descriptor)
- Particle.PyDirectParticleAttachment — DECLARES_PROPERTY → Particle.PyDirectParticleAttachment.scale (Runtime property descriptor)
- Particle.PyDirectParticleAttachment — INHERITS → BigWorld.PyAttachment (Runtime class __bases__)
- Particle.PyParticleSystemAction — DECLARES_PROPERTY → Particle.PyParticleSystemAction.delay (Runtime property descriptor)
- Particle.PyParticleSystemAction — DECLARES_PROPERTY → Particle.PyParticleSystemAction.minimumAge (Runtime property descriptor)
- Particle.PyParticleSystemAction — DECLARES_PROPERTY → Particle.PyParticleSystemAction.typeID (Runtime property descriptor)
- Particle.PyParticleSystemAction — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:10Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 52 relationships.
