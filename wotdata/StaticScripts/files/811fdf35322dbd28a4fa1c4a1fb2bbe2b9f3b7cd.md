# Static script analysis

- Source: scripts/client/HealthComponent.pyc
- Source type: loose
- Package: 
- SHA-1: d1417948541c6a2d55db165553c2df0a4b14ebc6
- Status: **BYTECODE_DECOMPILED**
- Module: HealthComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HealthComponent — class (line 8)
  - Bases: ReplicableDynamicScriptComponent; HealthComponentDescriptor
  - Decorators: Name(id='registerReplicableComponent', ctx=Load())
- HealthComponent.__init__ — method (line 12)
  - Arguments: self
- HealthComponent.set_health — method (line 16)
  - Arguments: self; oldHealth

## Imports and inheritance

- HealthComponent -> __future__ (IMPORTS, line 2)
- HealthComponent -> cgf_client_common.entity_dyn_components (IMPORTS, line 3)
- HealthComponent -> cgf_components_common.state_components (IMPORTS, line 4)
- HealthComponent -> cgf_script.registration (IMPORTS, line 5)
- HealthComponent -> Event (IMPORTS, line 6)
- HealthComponent.HealthComponent -> ReplicableDynamicScriptComponent (INHERITS, line 8)
- HealthComponent.HealthComponent -> HealthComponentDescriptor (INHERITS, line 8)

## Function and method calls

- HealthComponent.__init__ -> super().__init__ (line 13)
- HealthComponent.__init__ -> super (line 13)
- HealthComponent.__init__ -> Event (line 14)
- HealthComponent.set_health -> self.onHealthChanged (line 17)

## Attribute access

- super().__init__ [LOAD] (line 13)
- self.onHealthChanged [STORE] (line 14)
- self.onHealthChanged [LOAD] (line 17)
- self.health [LOAD] (line 17)
- self.maxHealth [LOAD] (line 17)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in HealthComponent.__init__ (line 14)

## Name references

- super in HealthComponent.__init__ (line 13)
- HealthComponent in HealthComponent.__init__ (line 13)
- self in HealthComponent.__init__ (line 13)
- self in HealthComponent.__init__ (line 14)
- Event in HealthComponent.__init__ (line 14)
- self in HealthComponent.set_health (line 17)
- oldHealth in HealthComponent.set_health (line 17)
- self in HealthComponent.set_health (line 17)
- self in HealthComponent.set_health (line 17)
