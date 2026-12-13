# Static script analysis

- Source: scripts/client/gui/impl/lobby/personal_missions_30/stage_view.py
- Source type: loose
- Package: 
- SHA-1: b546d1955543dd3b05ee023f454eecad5ff05e21
- Status: **SOURCE_PARSED**
- Module: stage_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AssemblingVideoView — class (line 13)
  - Bases: ViewImpl
- AssemblingVideoView.__init__ — method (line 15)
  - Arguments: self; layoutID; operationID; stageNumber; closingCallback
  - Defaults: Name(id='None', ctx=Load())
- AssemblingVideoView.__init__.settings — assignment (line 19)
- AssemblingVideoView.viewModel — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- AssemblingVideoView._onLoading — method (line 26)
  - Arguments: self
- AssemblingVideoView._finalize — method (line 33)
  - Arguments: self
- AssemblingVideoView._getEvents — method (line 39)
  - Arguments: self
- AssemblingVideoView.__startAssembling — method (line 42)
  - Arguments: self
- AssemblingVideoViewWindow — class (line 49)
  - Bases: WindowImpl
- AssemblingVideoViewWindow.__init__ — method (line 51)
  - Arguments: self; operationID; stageNumber; closingCallback
  - Defaults: Name(id='None', ctx=Load())

## Imports and inheritance

- stage_view -> __future__ (IMPORTS, line 2)
- stage_view -> typing (IMPORTS, line 3)
- stage_view -> SoundGroups (IMPORTS, line 4)
- stage_view -> frameworks.wulf (IMPORTS, line 5)
- stage_view -> gui.impl.gen (IMPORTS, line 6)
- stage_view -> gui.impl.gen.view_models.views.lobby.personal_missions_30.assembling_video_view_model (IMPORTS, line 7)
- stage_view -> gui.impl.lobby.personal_missions_30.views_helpers (IMPORTS, line 8)
- stage_view -> gui.impl.pub (IMPORTS, line 9)
- stage_view -> typing (IMPORTS, line 11)
- stage_view.AssemblingVideoView -> ViewImpl (INHERITS, line 13)
- stage_view.AssemblingVideoViewWindow -> WindowImpl (INHERITS, line 49)

## Function and method calls

- AssemblingVideoView.__init__ -> ViewSettings (line 19)
- AssemblingVideoView.__init__ -> AssemblingVideoViewModel (line 19)
- AssemblingVideoView.__init__ -> super().__init__ (line 20)
- AssemblingVideoView.__init__ -> super (line 20)
- AssemblingVideoView.viewModel -> super().getViewModel (line 24)
- AssemblingVideoView.viewModel -> super (line 24)
- AssemblingVideoView._onLoading -> super()._onLoading (line 27)
- AssemblingVideoView._onLoading -> super (line 27)
- AssemblingVideoView._onLoading -> setVideoOverlayOn (line 28)
- AssemblingVideoView._onLoading -> self.viewModel.transaction (line 29)
- AssemblingVideoView._onLoading -> tx.setOperationID (line 30)
- AssemblingVideoView._onLoading -> tx.setStageNumber (line 31)
- AssemblingVideoView._finalize -> self.__startAssembling (line 34)
- AssemblingVideoView._finalize -> SoundGroups.g_instance.playSound2D (line 35)
- AssemblingVideoView._finalize -> setVideoOverlayOff (line 36)
- AssemblingVideoView._finalize -> super()._finalize (line 37)
- AssemblingVideoView._finalize -> super (line 37)
- AssemblingVideoView._getEvents -> super()._getEvents (line 40)
- AssemblingVideoView._getEvents -> super (line 40)
- AssemblingVideoView.__startAssembling -> self.closingCallback (line 44)
- AssemblingVideoViewWindow.__init__ -> super().__init__ (line 52)
- AssemblingVideoViewWindow.__init__ -> super (line 52)
- AssemblingVideoViewWindow.__init__ -> AssemblingVideoView (line 52)
- AssemblingVideoViewWindow.__init__ -> R.views.mono.personal_missions_30.assembling_video (line 52)

## Attribute access

- self.operationID [STORE] (line 16)
- self.stageNumber [STORE] (line 17)
- self.closingCallback [STORE] (line 18)
- ViewFlags.VIEW [LOAD] (line 19)
- super().__init__ [LOAD] (line 20)
- super().getViewModel [LOAD] (line 24)
- super()._onLoading [LOAD] (line 27)
- self.viewModel.transaction [LOAD] (line 29)
- self.viewModel [LOAD] (line 29)
- tx.setOperationID [LOAD] (line 30)
- self.operationID [LOAD] (line 30)
- tx.setStageNumber [LOAD] (line 31)
- self.stageNumber [LOAD] (line 31)
- self.__startAssembling [LOAD] (line 34)
- SoundGroups.g_instance.playSound2D [LOAD] (line 35)
- SoundGroups.g_instance [LOAD] (line 35)
- super()._finalize [LOAD] (line 37)
- super()._getEvents [LOAD] (line 40)
- self.viewModel.startAssembling [LOAD] (line 40)
- self.viewModel [LOAD] (line 40)
- self.__startAssembling [LOAD] (line 40)
- self.closingCallback [LOAD] (line 43)
- self.closingCallback [LOAD] (line 44)
- self.closingCallback [STORE] (line 45)
- super().__init__ [LOAD] (line 52)
- WindowFlags.WINDOW [LOAD] (line 52)
- WindowFlags.WINDOW_FULLSCREEN [LOAD] (line 52)
- R.views.mono.personal_missions_30.assembling_video [LOAD] (line 52)
- R.views.mono.personal_missions_30 [LOAD] (line 52)
- R.views.mono [LOAD] (line 52)
- R.views [LOAD] (line 52)
- WindowLayer.FULLSCREEN_WINDOW [LOAD] (line 52)

## Control flow and exception handling

- IF in stage_view (line 10)
- ATTRIBUTE_ASSIGNMENT in AssemblingVideoView.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in AssemblingVideoView.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in AssemblingVideoView.__init__ (line 18)
- RETURN in AssemblingVideoView.viewModel (line 24)
- WITH in AssemblingVideoView._onLoading (line 29)
- RETURN in AssemblingVideoView._getEvents (line 40)
- IF in AssemblingVideoView.__startAssembling (line 43)
- ATTRIBUTE_ASSIGNMENT in AssemblingVideoView.__startAssembling (line 45)
- RETURN in AssemblingVideoView.__startAssembling (line 46)

## Name references

- TYPE_CHECKING in stage_view (line 10)
- self in AssemblingVideoView.__init__ (line 16)
- operationID in AssemblingVideoView.__init__ (line 16)
- self in AssemblingVideoView.__init__ (line 17)
- stageNumber in AssemblingVideoView.__init__ (line 17)
- self in AssemblingVideoView.__init__ (line 18)
- closingCallback in AssemblingVideoView.__init__ (line 18)
- ViewSettings in AssemblingVideoView.__init__ (line 19)
- layoutID in AssemblingVideoView.__init__ (line 19)
- ViewFlags in AssemblingVideoView.__init__ (line 19)
- AssemblingVideoViewModel in AssemblingVideoView.__init__ (line 19)
- super in AssemblingVideoView.__init__ (line 20)
- AssemblingVideoView in AssemblingVideoView.__init__ (line 20)
- self in AssemblingVideoView.__init__ (line 20)
- settings in AssemblingVideoView.__init__ (line 20)
- super in AssemblingVideoView.viewModel (line 24)
- AssemblingVideoView in AssemblingVideoView.viewModel (line 24)
- self in AssemblingVideoView.viewModel (line 24)
- super in AssemblingVideoView._onLoading (line 27)
- AssemblingVideoView in AssemblingVideoView._onLoading (line 27)
- self in AssemblingVideoView._onLoading (line 27)
- setVideoOverlayOn in AssemblingVideoView._onLoading (line 28)
- self in AssemblingVideoView._onLoading (line 29)
- tx in AssemblingVideoView._onLoading (line 30)
- self in AssemblingVideoView._onLoading (line 30)
- tx in AssemblingVideoView._onLoading (line 31)
- self in AssemblingVideoView._onLoading (line 31)
- self in AssemblingVideoView._finalize (line 34)
- SoundGroups in AssemblingVideoView._finalize (line 35)
- setVideoOverlayOff in AssemblingVideoView._finalize (line 36)
- super in AssemblingVideoView._finalize (line 37)
- AssemblingVideoView in AssemblingVideoView._finalize (line 37)
- self in AssemblingVideoView._finalize (line 37)
- super in AssemblingVideoView._getEvents (line 40)
- AssemblingVideoView in AssemblingVideoView._getEvents (line 40)
- self in AssemblingVideoView._getEvents (line 40)
- self in AssemblingVideoView._getEvents (line 40)
- self in AssemblingVideoView._getEvents (line 40)
- self in AssemblingVideoView.__startAssembling (line 43)
- None in AssemblingVideoView.__startAssembling (line 43)
- self in AssemblingVideoView.__startAssembling (line 44)
- self in AssemblingVideoView.__startAssembling (line 45)
- None in AssemblingVideoView.__startAssembling (line 45)
- super in AssemblingVideoViewWindow.__init__ (line 52)
- AssemblingVideoViewWindow in AssemblingVideoViewWindow.__init__ (line 52)
- self in AssemblingVideoViewWindow.__init__ (line 52)
- WindowFlags in AssemblingVideoViewWindow.__init__ (line 52)
- WindowFlags in AssemblingVideoViewWindow.__init__ (line 52)
- AssemblingVideoView in AssemblingVideoViewWindow.__init__ (line 52)
- R in AssemblingVideoViewWindow.__init__ (line 52)
- operationID in AssemblingVideoViewWindow.__init__ (line 52)
- stageNumber in AssemblingVideoViewWindow.__init__ (line 52)
- closingCallback in AssemblingVideoViewWindow.__init__ (line 52)
- WindowLayer in AssemblingVideoViewWindow.__init__ (line 52)
