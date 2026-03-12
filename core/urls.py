from django.urls import path
from core.views import (
    testing_view,
    TransactionListView,
    TransactionDetailView,
    BudgetListView,
    CategoryListView,
    CategoryDetailView
)

urlpatterns = [
    path('testing/', testing_view, name='testing'),

    # Transaction APIs
    path('transactions/', TransactionListView.as_view(), name='transaction-list'),
    path('transactions/<int:id>/', TransactionDetailView.as_view(), name='transaction-detail'),

    # Budget APIs
    path('budgets/', BudgetListView.as_view(), name='budget-list'),

    # Category APIs
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/<int:id>/', CategoryDetailView.as_view(), name='category-detail'),
]