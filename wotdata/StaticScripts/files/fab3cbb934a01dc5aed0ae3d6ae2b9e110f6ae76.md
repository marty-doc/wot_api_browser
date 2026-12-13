# Static script analysis

- Source: scripts/common/params_schemas/veh_playlists_schema.pyc
- Source type: loose
- Package: 
- SHA-1: 3079ad5dbf860078fe021e7edf24821bdb008acb
- Status: **BYTECODE_DECOMPILED**
- Module: veh_playlists_schema

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehPlaylistsConfigModel — class (line 7)
  - Bases: models.Model
- VehPlaylistsConfigModel.__slots__ — assignment (line 8)
- VehPlaylistsConfigModel.__init__ — method (line 10)
  - Arguments: self; isVehPlaylistsEnabled
- vehPlaylistsConfigSchema — assignment (line 15)

## Imports and inheritance

- veh_playlists_schema -> __future__ (IMPORTS, line 2)
- veh_playlists_schema -> game_params_common.schema (IMPORTS, line 3)
- veh_playlists_schema -> constants (IMPORTS, line 4)
- veh_playlists_schema -> dict2model (IMPORTS, line 5)
- veh_playlists_schema.VehPlaylistsConfigModel -> models.Model (INHERITS, line 7)

## Function and method calls

- VehPlaylistsConfigModel.__init__ -> super().__init__ (line 11)
- VehPlaylistsConfigModel.__init__ -> super (line 11)
- veh_playlists_schema -> GameParamsSchema (line 15)
- veh_playlists_schema -> d2mfields.Boolean (line 15)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self.isVehPlaylistsEnabled [STORE] (line 12)
- Configs.VEH_PLAYLISTS_CONFIG.value [LOAD] (line 15)
- Configs.VEH_PLAYLISTS_CONFIG [LOAD] (line 15)
- d2mfields.Boolean [LOAD] (line 15)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in VehPlaylistsConfigModel.__init__ (line 12)

## Name references

- super in VehPlaylistsConfigModel.__init__ (line 11)
- VehPlaylistsConfigModel in VehPlaylistsConfigModel.__init__ (line 11)
- self in VehPlaylistsConfigModel.__init__ (line 11)
- self in VehPlaylistsConfigModel.__init__ (line 12)
- isVehPlaylistsEnabled in VehPlaylistsConfigModel.__init__ (line 12)
- GameParamsSchema in veh_playlists_schema (line 15)
- VehPlaylistsConfigModel in veh_playlists_schema (line 15)
- Configs in veh_playlists_schema (line 15)
- d2mfields in veh_playlists_schema (line 15)
- VehPlaylistsConfigModel in veh_playlists_schema (line 15)
- True in veh_playlists_schema (line 15)
