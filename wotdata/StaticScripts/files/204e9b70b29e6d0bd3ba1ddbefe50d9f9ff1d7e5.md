# Static script analysis

- Source: scripts/client/comp7/gui/impl/lobby/tooltips/style3d_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: 6940f9d1961dd1235e740369490bfeba7c56f792
- Status: **BYTECODE_DECOMPILED**
- Module: style3d_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Style3dTooltip — class (line 12)
  - Bases: ViewImpl
- Style3dTooltip.__slots__ — assignment (line 13)
- Style3dTooltip.__c11nService — assignment (line 14)
- Style3dTooltip.__init__ — method (line 16)
  - Arguments: self; styleId; vehiclesStr; layoutID
  - Defaults: Name(id='None', ctx=Load()); Call(func=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Name(id='R', ctx=Load()), attr='views', ctx=Load()), attr='comp7', ctx=Load()), attr='mono', ctx=Load()), attr='lobby', ctx=Load()), attr='tooltips', ctx=Load()), attr='style3d_tooltip', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- Style3dTooltip.__init__.settings — assignment (line 17)
- Style3dTooltip.viewModel — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Style3dTooltip._onLoading — method (line 26)
  - Arguments: self; styleId; vehiclesStr
- Style3dTooltip._onLoading.customizationItem — assignment (line 30)
- Style3dTooltip._onLoading.vehiclesStr — assignment (line 31)

## Imports and inheritance

- style3d_tooltip -> __future__ (IMPORTS, line 2)
- style3d_tooltip -> comp7.gui.impl.gen.view_models.views.lobby.tooltips.style3d_tooltip_model (IMPORTS, line 3)
- style3d_tooltip -> frameworks.wulf (IMPORTS, line 4)
- style3d_tooltip -> gui.Scaleform.daapi.view.lobby.customization.shared (IMPORTS, line 5)
- style3d_tooltip -> gui.impl.gen (IMPORTS, line 6)
- style3d_tooltip -> gui.impl.pub (IMPORTS, line 7)
- style3d_tooltip -> gui.shared.gui_items (IMPORTS, line 8)
- style3d_tooltip -> helpers (IMPORTS, line 9)
- style3d_tooltip -> skeletons.gui.customization (IMPORTS, line 10)
- style3d_tooltip.Style3dTooltip -> ViewImpl (INHERITS, line 12)

## Function and method calls

- Style3dTooltip -> dependency.descriptor (line 14)
- Style3dTooltip.__init__ -> ViewSettings (line 17)
- Style3dTooltip.__init__ -> Style3dTooltipModel (line 18)
- Style3dTooltip.__init__ -> super().__init__ (line 20)
- Style3dTooltip.__init__ -> super (line 20)
- Style3dTooltip.viewModel -> super().getViewModel (line 24)
- Style3dTooltip.viewModel -> super (line 24)
- Style3dTooltip._onLoading -> self.viewModel.transaction (line 27)
- Style3dTooltip._onLoading -> model.setStyleId (line 28)
- Style3dTooltip._onLoading -> self.__c11nService.getItemByID (line 30)
- Style3dTooltip._onLoading -> getSuitableText (line 31)
- Style3dTooltip._onLoading -> model.setVehicles (line 32)

## Attribute access

- dependency.descriptor [LOAD] (line 14)
- settings.model [STORE] (line 18)
- settings.args [STORE] (line 19)
- super().__init__ [LOAD] (line 20)
- super().getViewModel [LOAD] (line 24)
- self.viewModel.transaction [LOAD] (line 27)
- self.viewModel [LOAD] (line 27)
- model.setStyleId [LOAD] (line 28)
- self.__c11nService.getItemByID [LOAD] (line 30)
- self.__c11nService [LOAD] (line 30)
- GUI_ITEM_TYPE.STYLE [LOAD] (line 30)
- model.setVehicles [LOAD] (line 32)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in Style3dTooltip.__init__ (line 18)
- ATTRIBUTE_ASSIGNMENT in Style3dTooltip.__init__ (line 19)
- RETURN in Style3dTooltip.viewModel (line 24)
- WITH in Style3dTooltip._onLoading (line 27)
- IF in Style3dTooltip._onLoading (line 29)
- RETURN in Style3dTooltip._onLoading (line 33)

## Name references

- dependency in Style3dTooltip (line 14)
- ICustomizationService in Style3dTooltip (line 14)
- ViewSettings in Style3dTooltip.__init__ (line 17)
- layoutID in Style3dTooltip.__init__ (line 17)
- settings in Style3dTooltip.__init__ (line 18)
- Style3dTooltipModel in Style3dTooltip.__init__ (line 18)
- settings in Style3dTooltip.__init__ (line 19)
- styleId in Style3dTooltip.__init__ (line 19)
- vehiclesStr in Style3dTooltip.__init__ (line 19)
- super in Style3dTooltip.__init__ (line 20)
- Style3dTooltip in Style3dTooltip.__init__ (line 20)
- self in Style3dTooltip.__init__ (line 20)
- settings in Style3dTooltip.__init__ (line 20)
- super in Style3dTooltip.viewModel (line 24)
- Style3dTooltip in Style3dTooltip.viewModel (line 24)
- self in Style3dTooltip.viewModel (line 24)
- self in Style3dTooltip._onLoading (line 27)
- model in Style3dTooltip._onLoading (line 28)
- styleId in Style3dTooltip._onLoading (line 28)
- vehiclesStr in Style3dTooltip._onLoading (line 29)
- None in Style3dTooltip._onLoading (line 29)
- self in Style3dTooltip._onLoading (line 30)
- GUI_ITEM_TYPE in Style3dTooltip._onLoading (line 30)
- styleId in Style3dTooltip._onLoading (line 30)
- getSuitableText in Style3dTooltip._onLoading (line 31)
- customizationItem in Style3dTooltip._onLoading (line 31)
- False in Style3dTooltip._onLoading (line 31)
- model in Style3dTooltip._onLoading (line 32)
- vehiclesStr in Style3dTooltip._onLoading (line 32)
