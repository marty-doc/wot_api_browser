# Static script analysis

- Source: scripts/client/gui/turret_gun_angles.py
- Source type: loose
- Package: 
- SHA-1: d63ebd4e461cf7037de85bb1cbc531c7bf90527d
- Status: **SOURCE_PARSED**
- Module: turret_gun_angles

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TurretAndGunAngles — class (line 6)
  - Bases: ITurretAndGunAngles
- TurretAndGunAngles.__init__ — method (line 8)
  - Arguments: self
- TurretAndGunAngles.init — method (line 12)
  - Arguments: self
- TurretAndGunAngles.reset — method (line 15)
  - Arguments: self
- TurretAndGunAngles.reset.cfg — assignment (line 16)
- TurretAndGunAngles.destroy — method (line 20)
  - Arguments: self
- TurretAndGunAngles.set — method (line 24)
  - Arguments: self; gunPitch; turretYaw
  - Defaults: Num(n=0.0); Num(n=0.0)
- TurretAndGunAngles.getTurretYaw — method (line 28)
  - Arguments: self
- TurretAndGunAngles.getGunPitch — method (line 31)
  - Arguments: self

## Imports and inheritance

- turret_gun_angles -> __future__ (IMPORTS, line 2)
- turret_gun_angles -> gui.ClientHangarSpace (IMPORTS, line 3)
- turret_gun_angles -> skeletons.gui.turret_gun_angles (IMPORTS, line 4)
- turret_gun_angles.TurretAndGunAngles -> ITurretAndGunAngles (INHERITS, line 6)

## Function and method calls

- TurretAndGunAngles.init -> self.reset (line 13)
- TurretAndGunAngles.reset -> hangarCFG (line 16)
- TurretAndGunAngles.reset -> cfg.get (line 17)
- TurretAndGunAngles.reset -> cfg.get (line 18)

## Attribute access

- self.__gunPitch [STORE] (line 9)
- self.__turretYaw [STORE] (line 10)
- self.reset [LOAD] (line 13)
- self.__gunPitch [STORE] (line 17)
- cfg.get [LOAD] (line 17)
- self.__turretYaw [STORE] (line 18)
- cfg.get [LOAD] (line 18)
- self.__gunPitch [STORE] (line 21)
- self.__turretYaw [STORE] (line 22)
- self.__gunPitch [STORE] (line 25)
- self.__turretYaw [STORE] (line 26)
- self.__turretYaw [LOAD] (line 29)
- self.__gunPitch [LOAD] (line 32)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.reset (line 17)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.reset (line 18)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.destroy (line 21)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.destroy (line 22)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.set (line 25)
- ATTRIBUTE_ASSIGNMENT in TurretAndGunAngles.set (line 26)
- RETURN in TurretAndGunAngles.getTurretYaw (line 29)
- RETURN in TurretAndGunAngles.getGunPitch (line 32)

## Name references

- self in TurretAndGunAngles.__init__ (line 9)
- self in TurretAndGunAngles.__init__ (line 10)
- self in TurretAndGunAngles.init (line 13)
- hangarCFG in TurretAndGunAngles.reset (line 16)
- self in TurretAndGunAngles.reset (line 17)
- cfg in TurretAndGunAngles.reset (line 17)
- self in TurretAndGunAngles.reset (line 18)
- cfg in TurretAndGunAngles.reset (line 18)
- self in TurretAndGunAngles.destroy (line 21)
- self in TurretAndGunAngles.destroy (line 22)
- self in TurretAndGunAngles.set (line 25)
- gunPitch in TurretAndGunAngles.set (line 25)
- self in TurretAndGunAngles.set (line 26)
- turretYaw in TurretAndGunAngles.set (line 26)
- self in TurretAndGunAngles.getTurretYaw (line 29)
- self in TurretAndGunAngles.getGunPitch (line 32)
