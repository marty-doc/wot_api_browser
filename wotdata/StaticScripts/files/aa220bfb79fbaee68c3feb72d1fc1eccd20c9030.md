# Static script analysis

- Source: scripts/common/commendations_schema.py
- Source type: loose
- Package: 
- SHA-1: 763c3651d7513e07557c3b32b4190593b898ab32
- Status: **SOURCE_PARSED**
- Module: commendations_schema

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CommendationsConfigModel — class (line 7)
  - Bases: models.Model
- CommendationsConfigModel.__slots__ — assignment (line 8)
- CommendationsConfigModel.__init__ — method (line 10)
  - Arguments: self; isLiveTagsEnabled; isCommendationsEnabled
- commendationsConfigSchema — assignment (line 16)

## Imports and inheritance

- commendations_schema -> __future__ (IMPORTS, line 2)
- commendations_schema -> game_params_common.base_manager (IMPORTS, line 3)
- commendations_schema -> constants (IMPORTS, line 4)
- commendations_schema -> dict2model (IMPORTS, line 5)
- commendations_schema.CommendationsConfigModel -> models.Model (INHERITS, line 7)

## Function and method calls

- CommendationsConfigModel.__init__ -> super().__init__ (line 11)
- CommendationsConfigModel.__init__ -> super (line 11)
- commendations_schema -> GameParamsSchema (line 16)
- commendations_schema -> d2mfields.Boolean (line 16)
- commendations_schema -> d2mfields.Boolean (line 17)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self.isCommendationsEnabled [STORE] (line 12)
- self.isLiveTagsEnabled [STORE] (line 13)
- Configs.COMMENDATIONS_CONFIG.value [LOAD] (line 16)
- Configs.COMMENDATIONS_CONFIG [LOAD] (line 16)
- d2mfields.Boolean [LOAD] (line 16)
- d2mfields.Boolean [LOAD] (line 17)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in CommendationsConfigModel.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in CommendationsConfigModel.__init__ (line 13)

## Name references

- super in CommendationsConfigModel.__init__ (line 11)
- CommendationsConfigModel in CommendationsConfigModel.__init__ (line 11)
- self in CommendationsConfigModel.__init__ (line 11)
- self in CommendationsConfigModel.__init__ (line 12)
- isCommendationsEnabled in CommendationsConfigModel.__init__ (line 12)
- self in CommendationsConfigModel.__init__ (line 13)
- isLiveTagsEnabled in CommendationsConfigModel.__init__ (line 13)
- GameParamsSchema in commendations_schema (line 16)
- CommendationsConfigModel in commendations_schema (line 16)
- Configs in commendations_schema (line 16)
- d2mfields in commendations_schema (line 16)
- d2mfields in commendations_schema (line 17)
- CommendationsConfigModel in commendations_schema (line 17)
- True in commendations_schema (line 17)
- True in commendations_schema (line 17)
