# Static script analysis

- Source: scripts/client/gui/impl/dialogs/sub_views/common/simple_text.py
- Source type: loose
- Package: 
- SHA-1: 988b1b8f0a4264273545c9e7f2394eb17f0464b8
- Status: **SOURCE_PARSED**
- Module: simple_text

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ImageSubstitution — assignment (line 14)
- SimpleText — class (line 17)
  - Bases: ViewImpl
- SimpleText.__slots__ — assignment (line 18)
- SimpleText._LAYOUT_DYN_ACCESSOR — assignment (line 19)
- SimpleText.__init__ — method (line 21)
  - Arguments: self; text; imageSubstitutions; layoutID
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- SimpleText.__init__.settings — assignment (line 22)
- SimpleText._onLoading — method (line 28)
  - Arguments: self; text; imageSubstitutions
- SimpleText._onLoading.viewModel — assignment (line 30)
- SimpleText._onLoading.substitutionList — assignment (line 33)
- SimpleText._onLoading.imageSubstitutionVM — assignment (line 35)
- SimpleText.updateText — method (line 44)
  - Arguments: self; text

## Imports and inheritance

- simple_text -> __future__ (IMPORTS, line 2)
- simple_text -> collections (IMPORTS, line 3)
- simple_text -> typing (IMPORTS, line 4)
- simple_text -> frameworks.wulf (IMPORTS, line 5)
- simple_text -> gui.impl.dialogs.dialog_template_utils (IMPORTS, line 6)
- simple_text -> gui.impl.gen (IMPORTS, line 7)
- simple_text -> gui.impl.gen.view_models.views.dialogs.sub_views.image_substitution_view_model (IMPORTS, line 8)
- simple_text -> gui.impl.gen.view_models.views.dialogs.sub_views.simple_text_view_model (IMPORTS, line 9)
- simple_text -> gui.impl.pub (IMPORTS, line 10)
- simple_text -> typing (IMPORTS, line 12)
- simple_text -> frameworks.wulf (IMPORTS, line 13)
- simple_text.SimpleText -> ViewImpl (INHERITS, line 17)

## Function and method calls

- simple_text -> namedtuple (line 14)
- SimpleText.__init__ -> ViewSettings (line 22)
- SimpleText.__init__ -> self._LAYOUT_DYN_ACCESSOR (line 22)
- SimpleText.__init__ -> SimpleTextViewModel (line 23)
- SimpleText.__init__ -> super().__init__ (line 26)
- SimpleText.__init__ -> super (line 26)
- SimpleText._onLoading -> super()._onLoading (line 29)
- SimpleText._onLoading -> super (line 29)
- SimpleText._onLoading -> self.getViewModel (line 30)
- SimpleText._onLoading -> viewModel.setText (line 31)
- SimpleText._onLoading -> toString (line 31)
- SimpleText._onLoading -> viewModel.getImageSubstitutions (line 33)
- SimpleText._onLoading -> ImageSubstitutionViewModel (line 35)
- SimpleText._onLoading -> imageSubstitutionVM.setPath (line 36)
- SimpleText._onLoading -> imageSubstitutionVM.setPlaceholder (line 37)
- SimpleText._onLoading -> imageSubstitutionVM.setMarginTop (line 38)
- SimpleText._onLoading -> imageSubstitutionVM.setMarginRight (line 39)
- SimpleText._onLoading -> imageSubstitutionVM.setMarginBottom (line 40)
- SimpleText._onLoading -> imageSubstitutionVM.setMarginLeft (line 41)
- SimpleText._onLoading -> substitutionList.addViewModel (line 42)
- SimpleText.updateText -> self.getViewModel().setText (line 45)
- SimpleText.updateText -> self.getViewModel (line 45)
- SimpleText.updateText -> toString (line 45)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 11)
- ImageSubstitution.__new__.__defaults__ [STORE] (line 15)
- ImageSubstitution.__new__ [LOAD] (line 15)
- R.views.dialogs.sub_views.common.SimpleText [LOAD] (line 19)
- R.views.dialogs.sub_views.common [LOAD] (line 19)
- R.views.dialogs.sub_views [LOAD] (line 19)
- R.views.dialogs [LOAD] (line 19)
- R.views [LOAD] (line 19)
- self._LAYOUT_DYN_ACCESSOR [LOAD] (line 22)
- settings.model [STORE] (line 23)
- settings.kwargs [STORE] (line 24)
- super().__init__ [LOAD] (line 26)
- super()._onLoading [LOAD] (line 29)
- self.getViewModel [LOAD] (line 30)
- viewModel.setText [LOAD] (line 31)
- viewModel.getImageSubstitutions [LOAD] (line 33)
- imageSubstitutionVM.setPath [LOAD] (line 36)
- subs.resourceID [LOAD] (line 36)
- imageSubstitutionVM.setPlaceholder [LOAD] (line 37)
- subs.placeholder [LOAD] (line 37)
- imageSubstitutionVM.setMarginTop [LOAD] (line 38)
- subs.marginTop [LOAD] (line 38)
- imageSubstitutionVM.setMarginRight [LOAD] (line 39)
- subs.marginRight [LOAD] (line 39)
- imageSubstitutionVM.setMarginBottom [LOAD] (line 40)
- subs.marginBottom [LOAD] (line 40)
- imageSubstitutionVM.setMarginLeft [LOAD] (line 41)
- subs.marginLeft [LOAD] (line 41)
- substitutionList.addViewModel [LOAD] (line 42)
- self.getViewModel().setText [LOAD] (line 45)
- self.getViewModel [LOAD] (line 45)

## Control flow and exception handling

- IF in simple_text (line 11)
- ATTRIBUTE_ASSIGNMENT in simple_text (line 15)
- ATTRIBUTE_ASSIGNMENT in SimpleText.__init__ (line 23)
- ATTRIBUTE_ASSIGNMENT in SimpleText.__init__ (line 24)
- IF in SimpleText._onLoading (line 32)
- FOR in SimpleText._onLoading (line 34)

## Name references

- typing in simple_text (line 11)
- namedtuple in simple_text (line 14)
- ImageSubstitution in simple_text (line 15)
- None in simple_text (line 15)
- R in SimpleText (line 19)
- ViewSettings in SimpleText.__init__ (line 22)
- layoutID in SimpleText.__init__ (line 22)
- self in SimpleText.__init__ (line 22)
- settings in SimpleText.__init__ (line 23)
- SimpleTextViewModel in SimpleText.__init__ (line 23)
- settings in SimpleText.__init__ (line 24)
- text in SimpleText.__init__ (line 24)
- imageSubstitutions in SimpleText.__init__ (line 25)
- super in SimpleText.__init__ (line 26)
- SimpleText in SimpleText.__init__ (line 26)
- self in SimpleText.__init__ (line 26)
- settings in SimpleText.__init__ (line 26)
- super in SimpleText._onLoading (line 29)
- SimpleText in SimpleText._onLoading (line 29)
- self in SimpleText._onLoading (line 29)
- args in SimpleText._onLoading (line 29)
- kwargs in SimpleText._onLoading (line 29)
- self in SimpleText._onLoading (line 30)
- viewModel in SimpleText._onLoading (line 31)
- toString in SimpleText._onLoading (line 31)
- text in SimpleText._onLoading (line 31)
- imageSubstitutions in SimpleText._onLoading (line 32)
- viewModel in SimpleText._onLoading (line 33)
- imageSubstitutions in SimpleText._onLoading (line 34)
- ImageSubstitutionViewModel in SimpleText._onLoading (line 35)
- imageSubstitutionVM in SimpleText._onLoading (line 36)
- subs in SimpleText._onLoading (line 36)
- imageSubstitutionVM in SimpleText._onLoading (line 37)
- subs in SimpleText._onLoading (line 37)
- imageSubstitutionVM in SimpleText._onLoading (line 38)
- subs in SimpleText._onLoading (line 38)
- imageSubstitutionVM in SimpleText._onLoading (line 39)
- subs in SimpleText._onLoading (line 39)
- imageSubstitutionVM in SimpleText._onLoading (line 40)
- subs in SimpleText._onLoading (line 40)
- imageSubstitutionVM in SimpleText._onLoading (line 41)
- subs in SimpleText._onLoading (line 41)
- substitutionList in SimpleText._onLoading (line 42)
- imageSubstitutionVM in SimpleText._onLoading (line 42)
- self in SimpleText.updateText (line 45)
- toString in SimpleText.updateText (line 45)
- text in SimpleText.updateText (line 45)
