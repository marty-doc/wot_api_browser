# Static script analysis

- Source: scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.pyc
- Source type: loose
- Package: 
- SHA-1: 2ec2da140d16a7c3153fd79cc545f5fbb2aefc3f
- Status: **BYTECODE_DECOMPILED**
- Module: manage_vehicle_playlists_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ManageableVehiclePlaylistsPresenter — class (line 11)
  - Bases: ViewComponent; EventSystemEntity
- ManageableVehiclePlaylistsPresenter.__vehiclePlaylistsCtrl — assignment (line 12)
- ManageableVehiclePlaylistsPresenter.__init__ — method (line 14)
  - Arguments: self
- ManageableVehiclePlaylistsPresenter.viewModel — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ManageableVehiclePlaylistsPresenter._getListeners — method (line 21)
  - Arguments: self
- ManageableVehiclePlaylistsPresenter._onLoading — method (line 24)
  - Arguments: self
- ManageableVehiclePlaylistsPresenter._getEvents — method (line 28)
  - Arguments: self
- ManageableVehiclePlaylistsPresenter.__handleContextMenuClicked — method (line 31)
  - Arguments: self; event
  - Defaults: Name(id='None', ctx=Load())
- ManageableVehiclePlaylistsPresenter.__onClose — method (line 34)
  - Arguments: self
- ManageableVehiclePlaylistsPresenter.__onSelectVehicle — method (line 37)
  - Arguments: self; id
  - Decorators: Call(func=Name(id='args2params', ctx=Load()), args=[Name(id='int', ctx=Load())], keywords=[], starargs=None, kwargs=None)
- ManageableVehiclePlaylistsPresenter.__updateModel — method (line 41)
  - Arguments: self; intCD

## Imports and inheritance

- manage_vehicle_playlists_presenter -> gui.Scaleform.framework.entities.EventSystemEntity (IMPORTS, line 2)
- manage_vehicle_playlists_presenter -> gui.impl.gen.view_models.views.lobby.hangar.manageable_vehicle_playlists_model (IMPORTS, line 3)
- manage_vehicle_playlists_presenter -> gui.impl.gui_decorators (IMPORTS, line 4)
- manage_vehicle_playlists_presenter -> gui.impl.pub.view_component (IMPORTS, line 5)
- manage_vehicle_playlists_presenter -> gui.shared (IMPORTS, line 6)
- manage_vehicle_playlists_presenter -> gui.shared.events (IMPORTS, line 7)
- manage_vehicle_playlists_presenter -> helpers (IMPORTS, line 8)
- manage_vehicle_playlists_presenter -> skeletons.gui.game_control (IMPORTS, line 9)
- manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter -> ViewComponent (INHERITS, line 11)
- manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter -> EventSystemEntity (INHERITS, line 11)

## Function and method calls

- ManageableVehiclePlaylistsPresenter -> dependency.descriptor (line 12)
- ManageableVehiclePlaylistsPresenter.__init__ -> super().__init__ (line 15)
- ManageableVehiclePlaylistsPresenter.__init__ -> super (line 15)
- ManageableVehiclePlaylistsPresenter.viewModel -> super().getViewModel (line 19)
- ManageableVehiclePlaylistsPresenter.viewModel -> super (line 19)
- ManageableVehiclePlaylistsPresenter._onLoading -> self.__updateModel (line 25)
- ManageableVehiclePlaylistsPresenter._onLoading -> super()._onLoading (line 26)
- ManageableVehiclePlaylistsPresenter._onLoading -> super (line 26)
- ManageableVehiclePlaylistsPresenter.__handleContextMenuClicked -> self.__updateModel (line 32)
- ManageableVehiclePlaylistsPresenter.__handleContextMenuClicked -> event.ctx.get (line 32)
- ManageableVehiclePlaylistsPresenter.__onClose -> self.__updateModel (line 35)
- ManageableVehiclePlaylistsPresenter.__onSelectVehicle -> self.__updateModel (line 39)
- ManageableVehiclePlaylistsPresenter.__updateModel -> model.setIntCD (line 43)

## Attribute access

- dependency.descriptor [LOAD] (line 12)
- super().__init__ [LOAD] (line 15)
- super().getViewModel [LOAD] (line 19)
- HangarVehicleEvent.ON_CONTEXT_MENU_CLICKED [LOAD] (line 22)
- self.__handleContextMenuClicked [LOAD] (line 22)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 22)
- self.__updateModel [LOAD] (line 25)
- self.viewModel.INVALID_VEHICLE_INTCD [LOAD] (line 25)
- self.viewModel [LOAD] (line 25)
- super()._onLoading [LOAD] (line 26)
- self.viewModel.onReset [LOAD] (line 29)
- self.viewModel [LOAD] (line 29)
- self.__onClose [LOAD] (line 29)
- self.viewModel.onSelectVehicle [LOAD] (line 29)
- self.viewModel [LOAD] (line 29)
- self.__onSelectVehicle [LOAD] (line 29)
- self.__updateModel [LOAD] (line 32)
- event.ctx.get [LOAD] (line 32)
- event.ctx [LOAD] (line 32)
- self.__updateModel [LOAD] (line 35)
- self.viewModel.INVALID_VEHICLE_INTCD [LOAD] (line 35)
- self.viewModel [LOAD] (line 35)
- self.__updateModel [LOAD] (line 39)
- self.viewModel [LOAD] (line 42)
- model.setIntCD [LOAD] (line 43)
- self.viewModel.INVALID_VEHICLE_INTCD [LOAD] (line 43)
- self.viewModel [LOAD] (line 43)

## Control flow and exception handling

- RETURN in ManageableVehiclePlaylistsPresenter.viewModel (line 19)
- RETURN in ManageableVehiclePlaylistsPresenter._getListeners (line 22)
- RETURN in ManageableVehiclePlaylistsPresenter._getEvents (line 29)
- WITH in ManageableVehiclePlaylistsPresenter.__updateModel (line 42)

## Name references

- dependency in ManageableVehiclePlaylistsPresenter (line 12)
- IVehiclePlaylistsController in ManageableVehiclePlaylistsPresenter (line 12)
- super in ManageableVehiclePlaylistsPresenter.__init__ (line 15)
- ManageableVehiclePlaylistsPresenter in ManageableVehiclePlaylistsPresenter.__init__ (line 15)
- self in ManageableVehiclePlaylistsPresenter.__init__ (line 15)
- ManageableVehiclePlaylistsModel in ManageableVehiclePlaylistsPresenter.__init__ (line 15)
- super in ManageableVehiclePlaylistsPresenter.viewModel (line 19)
- ManageableVehiclePlaylistsPresenter in ManageableVehiclePlaylistsPresenter.viewModel (line 19)
- self in ManageableVehiclePlaylistsPresenter.viewModel (line 19)
- HangarVehicleEvent in ManageableVehiclePlaylistsPresenter._getListeners (line 22)
- self in ManageableVehiclePlaylistsPresenter._getListeners (line 22)
- EVENT_BUS_SCOPE in ManageableVehiclePlaylistsPresenter._getListeners (line 22)
- self in ManageableVehiclePlaylistsPresenter._onLoading (line 25)
- self in ManageableVehiclePlaylistsPresenter._onLoading (line 25)
- super in ManageableVehiclePlaylistsPresenter._onLoading (line 26)
- ManageableVehiclePlaylistsPresenter in ManageableVehiclePlaylistsPresenter._onLoading (line 26)
- self in ManageableVehiclePlaylistsPresenter._onLoading (line 26)
- self in ManageableVehiclePlaylistsPresenter._getEvents (line 29)
- self in ManageableVehiclePlaylistsPresenter._getEvents (line 29)
- self in ManageableVehiclePlaylistsPresenter._getEvents (line 29)
- self in ManageableVehiclePlaylistsPresenter._getEvents (line 29)
- self in ManageableVehiclePlaylistsPresenter.__handleContextMenuClicked (line 32)
- event in ManageableVehiclePlaylistsPresenter.__handleContextMenuClicked (line 32)
- self in ManageableVehiclePlaylistsPresenter.__onClose (line 35)
- self in ManageableVehiclePlaylistsPresenter.__onClose (line 35)
- self in ManageableVehiclePlaylistsPresenter.__onSelectVehicle (line 39)
- id in ManageableVehiclePlaylistsPresenter.__onSelectVehicle (line 39)
- self in ManageableVehiclePlaylistsPresenter.__updateModel (line 42)
- model in ManageableVehiclePlaylistsPresenter.__updateModel (line 43)
- intCD in ManageableVehiclePlaylistsPresenter.__updateModel (line 43)
- intCD in ManageableVehiclePlaylistsPresenter.__updateModel (line 43)
- self in ManageableVehiclePlaylistsPresenter.__updateModel (line 43)
