# Static script analysis

- Source: scripts/client/gui/impl/lobby/common/tooltips/selected_rewards_tooltip_view.py
- Source type: loose
- Package: 
- SHA-1: 69edbf5218b571248dcbca102b641ea5db6b1798
- Status: **SOURCE_PARSED**
- Module: selected_rewards_tooltip_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SelectedRewardsTooltipView — class (line 9)
  - Bases: ViewImpl
- SelectedRewardsTooltipView.__slots__ — assignment (line 10)
- SelectedRewardsTooltipView.__init__ — method (line 12)
  - Arguments: self; cart; count
- SelectedRewardsTooltipView.__init__.settings — assignment (line 13)
- SelectedRewardsTooltipView.viewModel — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- SelectedRewardsTooltipView._onLoading — method (line 23)
  - Arguments: self
- SelectedRewardsTooltipView._onLoading.categories — assignment (line 26)
- SelectedRewardsTooltipView._onLoading.newCategory — assignment (line 29)
- SelectedRewardsTooltipView._onLoading.rewards — assignment (line 31)
- SelectedRewardsTooltipView._onLoading.newReward — assignment (line 34)

## Imports and inheritance

- selected_rewards_tooltip_view -> frameworks.wulf (IMPORTS, line 2)
- selected_rewards_tooltip_view -> gui.impl.gen (IMPORTS, line 3)
- selected_rewards_tooltip_view -> gui.impl.gen.view_models.views.lobby.common.tooltips.selected_rewards_tooltip_category_model (IMPORTS, line 4)
- selected_rewards_tooltip_view -> gui.impl.gen.view_models.views.lobby.common.tooltips.selected_rewards_tooltip_reward_model (IMPORTS, line 5)
- selected_rewards_tooltip_view -> gui.impl.gen.view_models.views.lobby.common.tooltips.selected_rewards_tooltip_view_model (IMPORTS, line 6)
- selected_rewards_tooltip_view -> gui.impl.pub (IMPORTS, line 7)
- selected_rewards_tooltip_view.SelectedRewardsTooltipView -> ViewImpl (INHERITS, line 9)

## Function and method calls

- SelectedRewardsTooltipView.__init__ -> ViewSettings (line 13)
- SelectedRewardsTooltipView.__init__ -> R.views.lobby.common.tooltips.SelectedRewardsTooltipView (line 13)
- SelectedRewardsTooltipView.__init__ -> SelectedRewardsTooltipViewModel (line 14)
- SelectedRewardsTooltipView.__init__ -> super().__init__ (line 17)
- SelectedRewardsTooltipView.__init__ -> super (line 17)
- SelectedRewardsTooltipView.viewModel -> super().getViewModel (line 21)
- SelectedRewardsTooltipView.viewModel -> super (line 21)
- SelectedRewardsTooltipView._onLoading -> self.viewModel.transaction (line 24)
- SelectedRewardsTooltipView._onLoading -> tx.setTotalSelected (line 25)
- SelectedRewardsTooltipView._onLoading -> tx.getCategories (line 26)
- SelectedRewardsTooltipView._onLoading -> categories.clear (line 27)
- SelectedRewardsTooltipView._onLoading -> self.__cart.iteritems (line 28)
- SelectedRewardsTooltipView._onLoading -> SelectedRewardsTooltipCategoryModel (line 29)
- SelectedRewardsTooltipView._onLoading -> newCategory.setType (line 30)
- SelectedRewardsTooltipView._onLoading -> newCategory.getRewards (line 31)
- SelectedRewardsTooltipView._onLoading -> rewards.clear (line 32)
- SelectedRewardsTooltipView._onLoading -> tabContent.iteritems (line 33)
- SelectedRewardsTooltipView._onLoading -> SelectedRewardsTooltipRewardModel (line 34)
- SelectedRewardsTooltipView._onLoading -> newReward.setType (line 35)
- SelectedRewardsTooltipView._onLoading -> newReward.setCount (line 36)
- SelectedRewardsTooltipView._onLoading -> len (line 36)
- SelectedRewardsTooltipView._onLoading -> rewards.addViewModel (line 37)
- SelectedRewardsTooltipView._onLoading -> categories.addViewModel (line 39)

## Attribute access

- R.views.lobby.common.tooltips.SelectedRewardsTooltipView [LOAD] (line 13)
- R.views.lobby.common.tooltips [LOAD] (line 13)
- R.views.lobby.common [LOAD] (line 13)
- R.views.lobby [LOAD] (line 13)
- R.views [LOAD] (line 13)
- settings.model [STORE] (line 14)
- self.__cart [STORE] (line 15)
- self.__count [STORE] (line 16)
- super().__init__ [LOAD] (line 17)
- super().getViewModel [LOAD] (line 21)
- self.viewModel.transaction [LOAD] (line 24)
- self.viewModel [LOAD] (line 24)
- tx.setTotalSelected [LOAD] (line 25)
- self.__count [LOAD] (line 25)
- tx.getCategories [LOAD] (line 26)
- categories.clear [LOAD] (line 27)
- self.__cart.iteritems [LOAD] (line 28)
- self.__cart [LOAD] (line 28)
- newCategory.setType [LOAD] (line 30)
- newCategory.getRewards [LOAD] (line 31)
- rewards.clear [LOAD] (line 32)
- tabContent.iteritems [LOAD] (line 33)
- newReward.setType [LOAD] (line 35)
- newReward.setCount [LOAD] (line 36)
- rewards.addViewModel [LOAD] (line 37)
- categories.addViewModel [LOAD] (line 39)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in SelectedRewardsTooltipView.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in SelectedRewardsTooltipView.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in SelectedRewardsTooltipView.__init__ (line 16)
- RETURN in SelectedRewardsTooltipView.viewModel (line 21)
- WITH in SelectedRewardsTooltipView._onLoading (line 24)
- FOR in SelectedRewardsTooltipView._onLoading (line 28)
- FOR in SelectedRewardsTooltipView._onLoading (line 33)

## Name references

- ViewSettings in SelectedRewardsTooltipView.__init__ (line 13)
- R in SelectedRewardsTooltipView.__init__ (line 13)
- settings in SelectedRewardsTooltipView.__init__ (line 14)
- SelectedRewardsTooltipViewModel in SelectedRewardsTooltipView.__init__ (line 14)
- self in SelectedRewardsTooltipView.__init__ (line 15)
- cart in SelectedRewardsTooltipView.__init__ (line 15)
- self in SelectedRewardsTooltipView.__init__ (line 16)
- count in SelectedRewardsTooltipView.__init__ (line 16)
- super in SelectedRewardsTooltipView.__init__ (line 17)
- SelectedRewardsTooltipView in SelectedRewardsTooltipView.__init__ (line 17)
- self in SelectedRewardsTooltipView.__init__ (line 17)
- settings in SelectedRewardsTooltipView.__init__ (line 17)
- super in SelectedRewardsTooltipView.viewModel (line 21)
- SelectedRewardsTooltipView in SelectedRewardsTooltipView.viewModel (line 21)
- self in SelectedRewardsTooltipView.viewModel (line 21)
- self in SelectedRewardsTooltipView._onLoading (line 24)
- tx in SelectedRewardsTooltipView._onLoading (line 25)
- self in SelectedRewardsTooltipView._onLoading (line 25)
- tx in SelectedRewardsTooltipView._onLoading (line 26)
- categories in SelectedRewardsTooltipView._onLoading (line 27)
- self in SelectedRewardsTooltipView._onLoading (line 28)
- SelectedRewardsTooltipCategoryModel in SelectedRewardsTooltipView._onLoading (line 29)
- newCategory in SelectedRewardsTooltipView._onLoading (line 30)
- tabName in SelectedRewardsTooltipView._onLoading (line 30)
- newCategory in SelectedRewardsTooltipView._onLoading (line 31)
- rewards in SelectedRewardsTooltipView._onLoading (line 32)
- tabContent in SelectedRewardsTooltipView._onLoading (line 33)
- SelectedRewardsTooltipRewardModel in SelectedRewardsTooltipView._onLoading (line 34)
- newReward in SelectedRewardsTooltipView._onLoading (line 35)
- rewardName in SelectedRewardsTooltipView._onLoading (line 35)
- newReward in SelectedRewardsTooltipView._onLoading (line 36)
- len in SelectedRewardsTooltipView._onLoading (line 36)
- rewardList in SelectedRewardsTooltipView._onLoading (line 36)
- rewardList in SelectedRewardsTooltipView._onLoading (line 36)
- rewards in SelectedRewardsTooltipView._onLoading (line 37)
- newReward in SelectedRewardsTooltipView._onLoading (line 37)
- categories in SelectedRewardsTooltipView._onLoading (line 39)
- newCategory in SelectedRewardsTooltipView._onLoading (line 39)
