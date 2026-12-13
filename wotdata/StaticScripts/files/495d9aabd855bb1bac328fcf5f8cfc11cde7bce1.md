# Static script analysis

- Source: scripts/common/holiday_ops_common/configs/piggy_bank_config.py
- Source type: loose
- Package: 
- SHA-1: 6e689500b781ea279f8e6574e0729c3788517d47
- Status: **SOURCE_PARSED**
- Module: piggy_bank_config

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PiggyBankConfig — class (line 7)
  - Bases: object
- PiggyBankConfig.__slots__ — assignment (line 8)
- PiggyBankConfig.__init__ — method (line 10)
  - Arguments: self; config
- PiggyBankConfig.getItems — method (line 13)
  - Arguments: self
- PiggyBankConfig.getItemByIndex — method (line 16)
  - Arguments: self; idx
- PiggyBankItem — class (line 23)
  - Bases: object
- PiggyBankItem.__slots__ — assignment (line 24)
- PiggyBankItem.__init__ — method (line 26)
  - Arguments: self; config
- PiggyBankItem.getID — method (line 29)
  - Arguments: self
- PiggyBankItem.getDependencies — method (line 32)
  - Arguments: self
- PiggyBankItem.getRewards — method (line 35)
  - Arguments: self
- PiggyBankItem.isActiveItem — method (line 38)
  - Arguments: self; dependenciesChecker
  - Defaults: Name(id='None', ctx=Load())
- PiggyBankItem.isActiveItem.dependencies — assignment (line 39)

## Imports and inheritance

- piggy_bank_config -> __future__ (IMPORTS, line 2)
- piggy_bank_config -> future.utils (IMPORTS, line 3)
- piggy_bank_config -> typing (IMPORTS, line 4)
- piggy_bank_config -> holiday_ops_common.settings (IMPORTS, line 5)
- piggy_bank_config.PiggyBankConfig -> object (INHERITS, line 7)
- piggy_bank_config.PiggyBankItem -> object (INHERITS, line 23)

## Function and method calls

- PiggyBankConfig.getItems -> lmap (line 14)
- PiggyBankConfig.getItemByIndex -> len (line 17)
- PiggyBankConfig.getItemByIndex -> PiggyBankItem (line 18)
- PiggyBankItem.getID -> self._config.get (line 30)
- PiggyBankItem.getDependencies -> self._config.get (line 33)
- PiggyBankItem.getRewards -> self._config.get (line 36)
- PiggyBankItem.isActiveItem -> self.getDependencies (line 39)
- PiggyBankItem.isActiveItem -> dependenciesChecker (line 43)

## Attribute access

- self._config [STORE] (line 11)
- self._config [LOAD] (line 14)
- self._config [LOAD] (line 17)
- self._config [LOAD] (line 18)
- self._config [STORE] (line 27)
- self._config.get [LOAD] (line 30)
- self._config [LOAD] (line 30)
- PiggyBankConsts.ID [LOAD] (line 30)
- self._config.get [LOAD] (line 33)
- self._config [LOAD] (line 33)
- PiggyBankConsts.DEPENDENCIES [LOAD] (line 33)
- self._config.get [LOAD] (line 36)
- self._config [LOAD] (line 36)
- PiggyBankConsts.REWARDS [LOAD] (line 36)
- self.getDependencies [LOAD] (line 39)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in PiggyBankConfig.__init__ (line 11)
- RETURN in PiggyBankConfig.getItems (line 14)
- IF in PiggyBankConfig.getItemByIndex (line 17)
- RETURN in PiggyBankConfig.getItemByIndex (line 18)
- RETURN in PiggyBankConfig.getItemByIndex (line 20)
- ATTRIBUTE_ASSIGNMENT in PiggyBankItem.__init__ (line 27)
- RETURN in PiggyBankItem.getID (line 30)
- RETURN in PiggyBankItem.getDependencies (line 33)
- RETURN in PiggyBankItem.getRewards (line 36)
- IF in PiggyBankItem.isActiveItem (line 40)
- RETURN in PiggyBankItem.isActiveItem (line 41)
- RETURN in PiggyBankItem.isActiveItem (line 43)

## Name references

- self in PiggyBankConfig.__init__ (line 11)
- config in PiggyBankConfig.__init__ (line 11)
- lmap in PiggyBankConfig.getItems (line 14)
- PiggyBankItem in PiggyBankConfig.getItems (line 14)
- self in PiggyBankConfig.getItems (line 14)
- idx in PiggyBankConfig.getItemByIndex (line 17)
- len in PiggyBankConfig.getItemByIndex (line 17)
- self in PiggyBankConfig.getItemByIndex (line 17)
- PiggyBankItem in PiggyBankConfig.getItemByIndex (line 18)
- self in PiggyBankConfig.getItemByIndex (line 18)
- idx in PiggyBankConfig.getItemByIndex (line 18)
- None in PiggyBankConfig.getItemByIndex (line 20)
- self in PiggyBankItem.__init__ (line 27)
- config in PiggyBankItem.__init__ (line 27)
- self in PiggyBankItem.getID (line 30)
- PiggyBankConsts in PiggyBankItem.getID (line 30)
- None in PiggyBankItem.getID (line 30)
- self in PiggyBankItem.getDependencies (line 33)
- PiggyBankConsts in PiggyBankItem.getDependencies (line 33)
- None in PiggyBankItem.getDependencies (line 33)
- self in PiggyBankItem.getRewards (line 36)
- PiggyBankConsts in PiggyBankItem.getRewards (line 36)
- None in PiggyBankItem.getRewards (line 36)
- self in PiggyBankItem.isActiveItem (line 39)
- dependenciesChecker in PiggyBankItem.isActiveItem (line 40)
- None in PiggyBankItem.isActiveItem (line 40)
- dependencies in PiggyBankItem.isActiveItem (line 40)
- None in PiggyBankItem.isActiveItem (line 40)
- True in PiggyBankItem.isActiveItem (line 41)
- dependenciesChecker in PiggyBankItem.isActiveItem (line 43)
- dependencies in PiggyBankItem.isActiveItem (line 43)
