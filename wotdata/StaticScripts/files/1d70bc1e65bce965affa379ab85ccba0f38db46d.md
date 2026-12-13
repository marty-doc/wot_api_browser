# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/manageable_vehicle_playlists_model.pyc
- Source type: loose
- Package: 
- SHA-1: 9d68c00a4527404ea089011c307b3a4ae3436687
- Status: **BYTECODE_DECOMPILED**
- Module: manageable_vehicle_playlists_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ManageableVehiclePlaylistsModel — class (line 4)
  - Bases: ViewModel
- ManageableVehiclePlaylistsModel.__slots__ — assignment (line 5)
- ManageableVehiclePlaylistsModel.INVALID_VEHICLE_INTCD — assignment (line 6)
- ManageableVehiclePlaylistsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=2)
- ManageableVehiclePlaylistsModel.getIntCD — method (line 11)
  - Arguments: self
- ManageableVehiclePlaylistsModel.setIntCD — method (line 14)
  - Arguments: self; value
- ManageableVehiclePlaylistsModel._initialize — method (line 17)
  - Arguments: self

## Imports and inheritance

- manageable_vehicle_playlists_model -> frameworks.wulf (IMPORTS, line 2)
- manageable_vehicle_playlists_model.ManageableVehiclePlaylistsModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- ManageableVehiclePlaylistsModel.__init__ -> super().__init__ (line 9)
- ManageableVehiclePlaylistsModel.__init__ -> super (line 9)
- ManageableVehiclePlaylistsModel.getIntCD -> self._getNumber (line 12)
- ManageableVehiclePlaylistsModel.setIntCD -> self._setNumber (line 15)
- ManageableVehiclePlaylistsModel._initialize -> super()._initialize (line 18)
- ManageableVehiclePlaylistsModel._initialize -> super (line 18)
- ManageableVehiclePlaylistsModel._initialize -> self._addNumberProperty (line 19)
- ManageableVehiclePlaylistsModel._initialize -> self._addCommand (line 20)
- ManageableVehiclePlaylistsModel._initialize -> self._addCommand (line 21)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- super()._initialize [LOAD] (line 18)
- self._addNumberProperty [LOAD] (line 19)
- self.onReset [STORE] (line 20)
- self._addCommand [LOAD] (line 20)
- self.onSelectVehicle [STORE] (line 21)
- self._addCommand [LOAD] (line 21)

## Control flow and exception handling

- RETURN in ManageableVehiclePlaylistsModel.getIntCD (line 12)
- ATTRIBUTE_ASSIGNMENT in ManageableVehiclePlaylistsModel._initialize (line 20)
- ATTRIBUTE_ASSIGNMENT in ManageableVehiclePlaylistsModel._initialize (line 21)

## Name references

- super in ManageableVehiclePlaylistsModel.__init__ (line 9)
- ManageableVehiclePlaylistsModel in ManageableVehiclePlaylistsModel.__init__ (line 9)
- self in ManageableVehiclePlaylistsModel.__init__ (line 9)
- properties in ManageableVehiclePlaylistsModel.__init__ (line 9)
- commands in ManageableVehiclePlaylistsModel.__init__ (line 9)
- self in ManageableVehiclePlaylistsModel.getIntCD (line 12)
- self in ManageableVehiclePlaylistsModel.setIntCD (line 15)
- value in ManageableVehiclePlaylistsModel.setIntCD (line 15)
- super in ManageableVehiclePlaylistsModel._initialize (line 18)
- ManageableVehiclePlaylistsModel in ManageableVehiclePlaylistsModel._initialize (line 18)
- self in ManageableVehiclePlaylistsModel._initialize (line 18)
- self in ManageableVehiclePlaylistsModel._initialize (line 19)
- self in ManageableVehiclePlaylistsModel._initialize (line 20)
- self in ManageableVehiclePlaylistsModel._initialize (line 20)
- self in ManageableVehiclePlaylistsModel._initialize (line 21)
- self in ManageableVehiclePlaylistsModel._initialize (line 21)
