# Static script analysis

- Source: scripts/client/LSBuffVehicleEffectsComponent.pyc
- Source type: loose
- Package: 
- SHA-1: c02e7ad5748e864e2cf914a829f7a66816b732da
- Status: **BYTECODE_DECOMPILED**
- Module: LSBuffVehicleEffectsComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LSBuffVehicleEffectsComponent — class (line 12)
  - Bases: LSBuffSequencesComponent
  - Decorators: Call(func=Name(id='groupComponent', ctx=Load()), args=[], keywords=[keyword(arg='moduleName', value=Call(func=Name(id='StrParam', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None))], starargs=None, kwargs=None)
- LSBuffVehicleEffectsComponent._guiSessionProvider — assignment (line 15)
- LSBuffVehicleEffectsComponent._START_TRIGGER — assignment (line 16)
- LSBuffVehicleEffectsComponent._DEATH_MODULE — assignment (line 17)
- LSBuffVehicleEffectsComponent.onDestroy — method (line 19)
  - Arguments: self
- LSBuffVehicleEffectsComponent._onAvatarReady — method (line 24)
  - Arguments: self
- LSBuffVehicleEffectsComponent._onShowDamageFromShot — method (line 29)
  - Arguments: self; attackerID; points; effectsIndex; damageFactor; lastMaterialIsShield
- LSBuffVehicleEffectsComponent._onShowDamageFromShot.decodedPoints — assignment (line 30)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot.maxPriorityHitPoint — assignment (line 33)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot.maxHitEffectCode — assignment (line 34)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot.hasPiercedHit — assignment (line 35)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot.moduleName — assignment (line 36)
- LSBuffVehicleEffectsComponent._onVehicleKilled — method (line 40)
  - Arguments: self; victimID

## Imports and inheritance

- LSBuffVehicleEffectsComponent -> __future__ (IMPORTS, line 2)
- LSBuffVehicleEffectsComponent -> BigWorld (IMPORTS, line 3)
- LSBuffVehicleEffectsComponent -> helpers (IMPORTS, line 4)
- LSBuffVehicleEffectsComponent -> LSBuffSequencesComponent (IMPORTS, line 5)
- LSBuffVehicleEffectsComponent -> skeletons.gui.battle_session (IMPORTS, line 6)
- LSBuffVehicleEffectsComponent -> dyn_components_groups (IMPORTS, line 7)
- LSBuffVehicleEffectsComponent -> xml_config_specs (IMPORTS, line 8)
- LSBuffVehicleEffectsComponent -> VehicleEffects (IMPORTS, line 9)
- LSBuffVehicleEffectsComponent -> constants (IMPORTS, line 10)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent -> LSBuffSequencesComponent (INHERITS, line 12)

## Function and method calls

- LSBuffVehicleEffectsComponent -> dependency.descriptor (line 15)
- LSBuffVehicleEffectsComponent.onDestroy -> BigWorld.player (line 21)
- LSBuffVehicleEffectsComponent.onDestroy -> super().onDestroy (line 22)
- LSBuffVehicleEffectsComponent.onDestroy -> super (line 22)
- LSBuffVehicleEffectsComponent._onAvatarReady -> super()._onAvatarReady (line 25)
- LSBuffVehicleEffectsComponent._onAvatarReady -> super (line 25)
- LSBuffVehicleEffectsComponent._onAvatarReady -> BigWorld.player (line 27)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot -> DamageFromShotDecoder.decodeHitPoints (line 30)
- LSBuffVehicleEffectsComponent._onShowDamageFromShot -> self._triggerEffects (line 38)
- LSBuffVehicleEffectsComponent._onVehicleKilled -> self._triggerEffects (line 43)

## Attribute access

- dependency.descriptor [LOAD] (line 15)
- self.entity.events.onShowDamageFromShot [STORE] (line 20)
- self.entity.events [LOAD] (line 20)
- self.entity [LOAD] (line 20)
- self._onShowDamageFromShot [LOAD] (line 20)
- BigWorld.player().arena.onVehicleKilled [STORE] (line 21)
- BigWorld.player().arena [LOAD] (line 21)
- BigWorld.player [LOAD] (line 21)
- self._onVehicleKilled [LOAD] (line 21)
- super().onDestroy [LOAD] (line 22)
- super()._onAvatarReady [LOAD] (line 25)
- self.entity.events.onShowDamageFromShot [STORE] (line 26)
- self.entity.events [LOAD] (line 26)
- self.entity [LOAD] (line 26)
- self._onShowDamageFromShot [LOAD] (line 26)
- BigWorld.player().arena.onVehicleKilled [STORE] (line 27)
- BigWorld.player().arena [LOAD] (line 27)
- BigWorld.player [LOAD] (line 27)
- self._onVehicleKilled [LOAD] (line 27)
- DamageFromShotDecoder.decodeHitPoints [LOAD] (line 30)
- self.entity.appearance.collisions [LOAD] (line 30)
- self.entity.appearance [LOAD] (line 30)
- self.entity [LOAD] (line 30)
- maxPriorityHitPoint.hitEffectCode [LOAD] (line 34)
- VEHICLE_HIT_EFFECT.PIERCED_HITS [LOAD] (line 35)
- maxPriorityHitPoint.componentName [LOAD] (line 36)
- self.groupComponentConfig.moduleName [LOAD] (line 37)
- self.groupComponentConfig [LOAD] (line 37)
- self._triggerEffects [LOAD] (line 38)
- self._START_TRIGGER [LOAD] (line 38)
- self.entity.id [LOAD] (line 41)
- self.entity [LOAD] (line 41)
- self.groupComponentConfig.moduleName [LOAD] (line 42)
- self.groupComponentConfig [LOAD] (line 42)
- self._DEATH_MODULE [LOAD] (line 42)
- self._triggerEffects [LOAD] (line 43)
- self._START_TRIGGER [LOAD] (line 43)

## Control flow and exception handling

- AUGMENTED_ASSIGNMENT in LSBuffVehicleEffectsComponent.onDestroy (line 20)
- AUGMENTED_ASSIGNMENT in LSBuffVehicleEffectsComponent.onDestroy (line 21)
- AUGMENTED_ASSIGNMENT in LSBuffVehicleEffectsComponent._onAvatarReady (line 26)
- AUGMENTED_ASSIGNMENT in LSBuffVehicleEffectsComponent._onAvatarReady (line 27)
- IF in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 31)
- RETURN in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 32)
- IF in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 37)
- IF in LSBuffVehicleEffectsComponent._onVehicleKilled (line 41)
- IF in LSBuffVehicleEffectsComponent._onVehicleKilled (line 42)

## Name references

- dependency in LSBuffVehicleEffectsComponent (line 15)
- IBattleSessionProvider in LSBuffVehicleEffectsComponent (line 15)
- self in LSBuffVehicleEffectsComponent.onDestroy (line 20)
- self in LSBuffVehicleEffectsComponent.onDestroy (line 20)
- BigWorld in LSBuffVehicleEffectsComponent.onDestroy (line 21)
- self in LSBuffVehicleEffectsComponent.onDestroy (line 21)
- super in LSBuffVehicleEffectsComponent.onDestroy (line 22)
- LSBuffVehicleEffectsComponent in LSBuffVehicleEffectsComponent.onDestroy (line 22)
- self in LSBuffVehicleEffectsComponent.onDestroy (line 22)
- super in LSBuffVehicleEffectsComponent._onAvatarReady (line 25)
- LSBuffVehicleEffectsComponent in LSBuffVehicleEffectsComponent._onAvatarReady (line 25)
- self in LSBuffVehicleEffectsComponent._onAvatarReady (line 25)
- self in LSBuffVehicleEffectsComponent._onAvatarReady (line 26)
- self in LSBuffVehicleEffectsComponent._onAvatarReady (line 26)
- BigWorld in LSBuffVehicleEffectsComponent._onAvatarReady (line 27)
- self in LSBuffVehicleEffectsComponent._onAvatarReady (line 27)
- DamageFromShotDecoder in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 30)
- points in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 30)
- self in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 30)
- decodedPoints in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 31)
- decodedPoints in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 33)
- maxPriorityHitPoint in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 34)
- maxHitEffectCode in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 35)
- VEHICLE_HIT_EFFECT in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 35)
- maxPriorityHitPoint in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 36)
- hasPiercedHit in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 37)
- moduleName in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 37)
- self in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 37)
- self in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 38)
- self in LSBuffVehicleEffectsComponent._onShowDamageFromShot (line 38)
- self in LSBuffVehicleEffectsComponent._onVehicleKilled (line 41)
- victimID in LSBuffVehicleEffectsComponent._onVehicleKilled (line 41)
- self in LSBuffVehicleEffectsComponent._onVehicleKilled (line 42)
- self in LSBuffVehicleEffectsComponent._onVehicleKilled (line 42)
- self in LSBuffVehicleEffectsComponent._onVehicleKilled (line 43)
- self in LSBuffVehicleEffectsComponent._onVehicleKilled (line 43)
