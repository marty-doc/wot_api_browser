# Pixie runtime API

- Module: Pixie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:20Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### Pixie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "InfluxInvalidateParticlesCache", 
    "InfluxPSA", 
    "MetaParticleSystem", 
    "create", 
    "createBG", 
    "prerequisites"
  ]
}

### Pixie.InfluxInvalidateParticlesCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

InfluxInvalidateParticlesCache() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "InfluxInvalidateParticlesCache() -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.InfluxPSA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MultRate"
  ], 
  "bases": [
    "Particle.PyParticleSystemAction"
  ]
}

### Pixie.InfluxPSA.MultRate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

MultRate(self: Pixie.InfluxPSA, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Pixie.InfluxPSA", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "MultRate(self: Pixie.InfluxPSA, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem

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

### Pixie.MetaParticleSystem.addSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSystem(self: Pixie.MetaParticleSystem, arg0: Particle.ParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSystem(self: Pixie.MetaParticleSystem, arg0: Particle.ParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.applyModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyModifiers(self: Pixie.MetaParticleSystem, arg0: Dict[unicode, Union[bool, int]]) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyModifiers(self: Pixie.MetaParticleSystem, arg0: Dict[unicode, Union[bool, int]]) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: Pixie.MetaParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clone(self: Pixie.MetaParticleSystem) -> Pixie.MetaParticleSystem


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clone(self: Pixie.MetaParticleSystem) -> Pixie.MetaParticleSystem\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.drawOrder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.duration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

duration(self: Pixie.MetaParticleSystem) -> float


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "duration(self: Pixie.MetaParticleSystem) -> float\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.force

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

force(self: Pixie.MetaParticleSystem, value: Optional[int] = None) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "force(self: Pixie.MetaParticleSystem, value: Optional[int] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.forceKill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceKill(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceKill(self: Pixie.MetaParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: Pixie.MetaParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "load(self: Pixie.MetaParticleSystem, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.nSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

nSystems(self: Pixie.MetaParticleSystem) -> int


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "nSystems(self: Pixie.MetaParticleSystem) -> int\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.particlesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

particlesCount(self: Pixie.MetaParticleSystem) -> int


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "particlesCount(self: Pixie.MetaParticleSystem) -> int\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.removeAllSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAllSystems(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeAllSystems(self: Pixie.MetaParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.removeSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeSystem(self: Pixie.MetaParticleSystem, arg0: Union[Particle.ParticleSystem, unicode]) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeSystem(self: Pixie.MetaParticleSystem, arg0: Union[Particle.ParticleSystem, unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.render

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

render(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "render(self: Pixie.MetaParticleSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: Pixie.MetaParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: Pixie.MetaParticleSystem, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.system

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

system(self: Pixie.MetaParticleSystem, arg0: Union[int, unicode]) -> Particle.ParticleSystem


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "system(self: Pixie.MetaParticleSystem, arg0: Union[int, unicode]) -> Particle.ParticleSystem\n", 
    "kind": "native_callable"
  }
}

### Pixie.MetaParticleSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: Pixie.MetaParticleSystem, dTime: float = 0.019999999552965164) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: Pixie.MetaParticleSystem, dTime: float = 0.019999999552965164) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.create

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

create(arg0: unicode) -> Particle.PyDirectParticleAttachment


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "create(arg0: unicode) -> Particle.PyDirectParticleAttachment\n", 
    "kind": "native_callable"
  }
}

### Pixie.createBG

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createBG(arg0: unicode, arg1: function, arg2: object) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createBG(arg0: unicode, arg1: function, arg2: object) -> None\n", 
    "kind": "native_callable"
  }
}

### Pixie.prerequisites

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

prerequisites(arg0: ResMgr.DataSection) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "prerequisites(arg0: ResMgr.DataSection) -> object\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Pixie.InfluxPSA — DECLARES_METHOD → Pixie.InfluxPSA.MultRate (Runtime class dictionary)
- Pixie.InfluxPSA — INHERITS → Particle.PyParticleSystemAction (Runtime class __bases__)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.addSystem (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.applyModifiers (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.clear (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.clone (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.duration (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.force (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.forceKill (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.load (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.nSystems (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.particlesCount (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.removeAllSystems (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.removeSystem (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.render (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.save (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.system (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_METHOD → Pixie.MetaParticleSystem.update (Runtime class dictionary)
- Pixie.MetaParticleSystem — DECLARES_PROPERTY → Pixie.MetaParticleSystem.drawOrder (Runtime property descriptor)
- Pixie.MetaParticleSystem — DECLARES_PROPERTY → Pixie.MetaParticleSystem.scale (Runtime property descriptor)
- Pixie.MetaParticleSystem — INHERITS → BigWorld.PyAttachment (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:20Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 21 relationships.
