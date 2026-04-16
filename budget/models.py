from django.db import models


class Category(models.Model):
    CATEGORY_TYPES = [('income', '수입'), ('expense', '지출')]
    name = models.CharField(max_length=50, verbose_name='카테고리명')
    category_type = models.CharField(max_length=10, choices=CATEGORY_TYPES, verbose_name='유형')
    icon = models.CharField(max_length=10, default='💰', verbose_name='아이콘')
    color = models.CharField(max_length=20, default='#4CAF50', verbose_name='색상')

    class Meta:
        verbose_name = '카테고리'
        verbose_name_plural = '카테고리 목록'
        ordering = ['category_type', 'name']

    def __str__(self):
        return f"{self.icon} {self.name}"


class Transaction(models.Model):
    TRANSACTION_TYPES = [('income', '수입'), ('expense', '지출')]
    title       = models.CharField(max_length=100, verbose_name='내용')
    amount      = models.DecimalField(max_digits=12, decimal_places=0, verbose_name='금액')
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES, verbose_name='유형')
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name='카테고리')
    date        = models.DateField(verbose_name='날짜')
    note        = models.TextField(blank=True, verbose_name='메모')
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '거래 내역'
        verbose_name_plural = '거래 내역 목록'
        ordering = ['-date', '-created_at']

    def __str__(self):
        sign = '+' if self.transaction_type == 'income' else '-'
        return f"{self.date} | {self.title} {sign}{int(self.amount):,}원"
