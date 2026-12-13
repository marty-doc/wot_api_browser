# Static script analysis

- Source: scripts/common/pet_system_common/BonusConfig.py
- Source type: loose
- Package: 
- SHA-1: 4905941e832cc184d7c82b143df6a65b165923f8
- Status: **SOURCE_PARSED**
- Module: BonusConfig

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BonusConfig — class (line 8)
  - Bases: object
- BonusConfig.__init__ — method (line 10)
  - Arguments: self; config
- BonusConfig.getBonuses — method (line 13)
  - Arguments: self
- BonusConfig.getBonusById — method (line 16)
  - Arguments: self; bonusID
- BonusConfig.getBonusResources — method (line 19)
  - Arguments: self; bonusID

## Imports and inheritance

- BonusConfig -> __future__ (IMPORTS, line 2)
- BonusConfig -> typing (IMPORTS, line 3)
- BonusConfig -> pet_system_common.pet_constants (IMPORTS, line 4)
- BonusConfig -> typing (IMPORTS, line 6)
- BonusConfig.BonusConfig -> object (INHERITS, line 8)

## Function and method calls

- BonusConfig.getBonusById -> self._config.get (line 17)
- BonusConfig.getBonusResources -> self.getBonusById().get (line 20)
- BonusConfig.getBonusResources -> self.getBonusById (line 20)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 5)
- self._config [STORE] (line 11)
- self._config [LOAD] (line 14)
- self._config.get [LOAD] (line 17)
- self._config [LOAD] (line 17)
- self.getBonusById().get [LOAD] (line 20)
- self.getBonusById [LOAD] (line 20)
- pc.BONUS_RESOURCE [LOAD] (line 20)
- pc.EMPTY_BONUS [LOAD] (line 20)

## Control flow and exception handling

- IF in BonusConfig (line 5)
- ATTRIBUTE_ASSIGNMENT in BonusConfig.__init__ (line 11)
- RETURN in BonusConfig.getBonuses (line 14)
- RETURN in BonusConfig.getBonusById (line 17)
- RETURN in BonusConfig.getBonusResources (line 20)

## Name references

- typing in BonusConfig (line 5)
- self in BonusConfig.__init__ (line 11)
- config in BonusConfig.__init__ (line 11)
- self in BonusConfig.getBonuses (line 14)
- self in BonusConfig.getBonusById (line 17)
- bonusID in BonusConfig.getBonusById (line 17)
- self in BonusConfig.getBonusResources (line 20)
- bonusID in BonusConfig.getBonusResources (line 20)
- pc in BonusConfig.getBonusResources (line 20)
- pc in BonusConfig.getBonusResources (line 20)
