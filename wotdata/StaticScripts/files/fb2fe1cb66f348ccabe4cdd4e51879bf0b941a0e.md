# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/directive_conversion_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: 50e64d0b6526908133da7572c240912ea88ee9a8
- Status: **BYTECODE_DECOMPILED**
- Module: directive_conversion_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DirectiveConversionTooltipModel — class (line 5)
  - Bases: ViewModel
- DirectiveConversionTooltipModel.__slots__ — assignment (line 6)
- DirectiveConversionTooltipModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- DirectiveConversionTooltipModel.oldDirective — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- DirectiveConversionTooltipModel.getOldDirectiveType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DirectiveConversionTooltipModel.newDirective — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- DirectiveConversionTooltipModel.getNewDirectiveType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DirectiveConversionTooltipModel.getAmount — method (line 27)
  - Arguments: self
- DirectiveConversionTooltipModel.setAmount — method (line 30)
  - Arguments: self; value
- DirectiveConversionTooltipModel._initialize — method (line 33)
  - Arguments: self

## Imports and inheritance

- directive_conversion_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- directive_conversion_tooltip_model -> gui.impl.gen.view_models.views.lobby.crew.tooltips.directive_conversion_directive_model (IMPORTS, line 3)
- directive_conversion_tooltip_model.DirectiveConversionTooltipModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- DirectiveConversionTooltipModel.__init__ -> super().__init__ (line 9)
- DirectiveConversionTooltipModel.__init__ -> super (line 9)
- DirectiveConversionTooltipModel.oldDirective -> self._getViewModel (line 13)
- DirectiveConversionTooltipModel.newDirective -> self._getViewModel (line 21)
- DirectiveConversionTooltipModel.getAmount -> self._getNumber (line 28)
- DirectiveConversionTooltipModel.setAmount -> self._setNumber (line 31)
- DirectiveConversionTooltipModel._initialize -> super()._initialize (line 34)
- DirectiveConversionTooltipModel._initialize -> super (line 34)
- DirectiveConversionTooltipModel._initialize -> self._addViewModelProperty (line 35)
- DirectiveConversionTooltipModel._initialize -> DirectiveConversionDirectiveModel (line 35)
- DirectiveConversionTooltipModel._initialize -> self._addViewModelProperty (line 36)
- DirectiveConversionTooltipModel._initialize -> DirectiveConversionDirectiveModel (line 36)
- DirectiveConversionTooltipModel._initialize -> self._addNumberProperty (line 37)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getViewModel [LOAD] (line 21)
- self._getNumber [LOAD] (line 28)
- self._setNumber [LOAD] (line 31)
- super()._initialize [LOAD] (line 34)
- self._addViewModelProperty [LOAD] (line 35)
- self._addViewModelProperty [LOAD] (line 36)
- self._addNumberProperty [LOAD] (line 37)

## Control flow and exception handling

- RETURN in DirectiveConversionTooltipModel.oldDirective (line 13)
- RETURN in DirectiveConversionTooltipModel.getOldDirectiveType (line 17)
- RETURN in DirectiveConversionTooltipModel.newDirective (line 21)
- RETURN in DirectiveConversionTooltipModel.getNewDirectiveType (line 25)
- RETURN in DirectiveConversionTooltipModel.getAmount (line 28)

## Name references

- super in DirectiveConversionTooltipModel.__init__ (line 9)
- DirectiveConversionTooltipModel in DirectiveConversionTooltipModel.__init__ (line 9)
- self in DirectiveConversionTooltipModel.__init__ (line 9)
- properties in DirectiveConversionTooltipModel.__init__ (line 9)
- commands in DirectiveConversionTooltipModel.__init__ (line 9)
- self in DirectiveConversionTooltipModel.oldDirective (line 13)
- DirectiveConversionDirectiveModel in DirectiveConversionTooltipModel.getOldDirectiveType (line 17)
- self in DirectiveConversionTooltipModel.newDirective (line 21)
- DirectiveConversionDirectiveModel in DirectiveConversionTooltipModel.getNewDirectiveType (line 25)
- self in DirectiveConversionTooltipModel.getAmount (line 28)
- self in DirectiveConversionTooltipModel.setAmount (line 31)
- value in DirectiveConversionTooltipModel.setAmount (line 31)
- super in DirectiveConversionTooltipModel._initialize (line 34)
- DirectiveConversionTooltipModel in DirectiveConversionTooltipModel._initialize (line 34)
- self in DirectiveConversionTooltipModel._initialize (line 34)
- self in DirectiveConversionTooltipModel._initialize (line 35)
- DirectiveConversionDirectiveModel in DirectiveConversionTooltipModel._initialize (line 35)
- self in DirectiveConversionTooltipModel._initialize (line 36)
- DirectiveConversionDirectiveModel in DirectiveConversionTooltipModel._initialize (line 36)
- self in DirectiveConversionTooltipModel._initialize (line 37)
