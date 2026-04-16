from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Q
from django.utils import timezone
from django.contrib import messages
from datetime import date
import json

from .models import Category, Transaction
from .forms import TransactionForm


def dashboard(request):
    today = date.today()
    year = int(request.GET.get('year', today.year))
    month = int(request.GET.get('month', today.month))

    qs = Transaction.objects.filter(date__year=year, date__month=month)

    total_income  = qs.filter(transaction_type='income').aggregate(s=Sum('amount'))['s'] or 0
    total_expense = qs.filter(transaction_type='expense').aggregate(s=Sum('amount'))['s'] or 0
    balance = total_income - total_expense

    # 카테고리별 지출 (파이차트)
    expense_by_cat = (
        qs.filter(transaction_type='expense')
        .values('category__name', 'category__color', 'category__icon')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    pie_labels  = [f"{r['category__icon']} {r['category__name']}" for r in expense_by_cat]
    pie_values  = [float(r['total']) for r in expense_by_cat]
    pie_colors  = [r['category__color'] for r in expense_by_cat]

    # 최근 10건
    recent = Transaction.objects.select_related('category')[:10]

    # 이전/다음 달 링크
    if month == 1:
        prev_year, prev_month = year - 1, 12
    else:
        prev_year, prev_month = year, month - 1
    if month == 12:
        next_year, next_month = year + 1, 1
    else:
        next_year, next_month = year, month + 1

    context = {
        'year': year, 'month': month,
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
        'pie_labels': json.dumps(pie_labels, ensure_ascii=False),
        'pie_values': json.dumps(pie_values),
        'pie_colors': json.dumps(pie_colors),
        'recent': recent,
        'prev_year': prev_year, 'prev_month': prev_month,
        'next_year': next_year, 'next_month': next_month,
    }
    return render(request, 'budget/dashboard.html', context)


def transaction_list(request):
    qs = Transaction.objects.select_related('category').all()

    ttype = request.GET.get('type', '')
    cat   = request.GET.get('category', '')
    q     = request.GET.get('q', '')

    if ttype:
        qs = qs.filter(transaction_type=ttype)
    if cat:
        qs = qs.filter(category_id=cat)
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(note__icontains=q))

    categories = Category.objects.all()
    context = {'transactions': qs, 'categories': categories,
               'ttype': ttype, 'cat': cat, 'q': q}
    return render(request, 'budget/transaction_list.html', context)


def transaction_create(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '거래 내역이 추가되었습니다.')
            return redirect('dashboard')
    else:
        form = TransactionForm()
    return render(request, 'budget/transaction_form.html', {'form': form, 'title': '거래 추가'})


def transaction_update(request, pk):
    obj = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, '거래 내역이 수정되었습니다.')
            return redirect('transaction_list')
    else:
        form = TransactionForm(instance=obj)
    return render(request, 'budget/transaction_form.html', {'form': form, 'title': '거래 수정'})


def transaction_delete(request, pk):
    obj = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, '거래 내역이 삭제되었습니다.')
        return redirect('transaction_list')
    return render(request, 'budget/transaction_confirm_delete.html', {'obj': obj})
