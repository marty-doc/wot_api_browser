# Pixie runtime API

- Module: Pixie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:19Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### Pixie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "callable": true
}

### Pixie.InfluxPSA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "Pixie.InfluxPSA"
}

### Pixie.MetaParticleSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.applyModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyModifiers(self: Pixie.MetaParticleSystem, arg0: Dict[unicode, Union[bool, int]]) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clone(self: Pixie.MetaParticleSystem) -> Pixie.MetaParticleSystem


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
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
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.force

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

force(self: Pixie.MetaParticleSystem, value: Optional[int] = None) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.forceKill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceKill(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

load(self: Pixie.MetaParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.nSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

nSystems(self: Pixie.MetaParticleSystem) -> int


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.particlesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

particlesCount(self: Pixie.MetaParticleSystem) -> int


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.removeAllSystems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeAllSystems(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.removeSystem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeSystem(self: Pixie.MetaParticleSystem, arg0: Union[Particle.ParticleSystem, unicode]) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.render

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

render(self: Pixie.MetaParticleSystem) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: Pixie.MetaParticleSystem, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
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
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.MetaParticleSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: Pixie.MetaParticleSystem, dTime: float = 0.019999999552965164) -> None


Attributes JSON:
{
  "owner_class": "Pixie.MetaParticleSystem"
}

### Pixie.create

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

create(arg0: unicode) -> Particle.PyDirectParticleAttachment


Attributes JSON:
{
  "callable": true
}

### Pixie.createBG

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createBG(arg0: unicode, arg1: function, arg2: object) -> None


Attributes JSON:
{
  "callable": true
}

### Pixie.prerequisites

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

prerequisites(arg0: ResMgr.DataSection) -> object


Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:35:19Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 21 relationships.
