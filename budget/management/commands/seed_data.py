from django.core.management.base import BaseCommand
from budget.models import Category, Transaction
from decimal import Decimal
import datetime

class Command(BaseCommand):
    help = '샘플 데이터 생성'

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        Transaction.objects.all().delete()

        income_cats = [
            ('월급', '💼', '#4caf50'),
            ('부업', '💻', '#8bc34a'),
            ('용돈', '🎁', '#cddc39'),
        ]
        expense_cats = [
            ('식비', '🍚', '#f44336'),
            ('교통', '🚇', '#ff5722'),
            ('쇼핑', '🛍️', '#e91e63'),
            ('통신', '📱', '#9c27b0'),
            ('의료', '💊', '#3f51b5'),
            ('여가', '🎬', '#2196f3'),
            ('공과금', '🏠', '#00bcd4'),
        ]

        cats = {}
        for name, icon, color in income_cats:
            c = Category.objects.create(name=name, category_type='income', icon=icon, color=color)
            cats[name] = c
        for name, icon, color in expense_cats:
            c = Category.objects.create(name=name, category_type='expense', icon=icon, color=color)
            cats[name] = c

        today = datetime.date.today()
        def d(offset): return today - datetime.timedelta(days=offset)

        transactions = [
            # 이번달 수입
            ('3월 월급', Decimal('2800000'), 'income', cats['월급'], d(15), ''),
            ('프리랜서 작업', Decimal('350000'), 'income', cats['부업'], d(10), 'React 개발'),
            ('부모님 용돈', Decimal('200000'), 'income', cats['용돈'], d(5), ''),
            # 이번달 지출
            ('마트 장보기', Decimal('87500'), 'expense', cats['식비'], d(1), '주말 장보기'),
            ('점심 식사', Decimal('12000'), 'expense', cats['식비'], d(2), ''),
            ('스타벅스', Decimal('6500'), 'expense', cats['식비'], d(3), '아이스 아메리카노'),
            ('지하철 교통카드', Decimal('50000'), 'expense', cats['교통'], d(4), ''),
            ('쿠팡 주문', Decimal('135000'), 'expense', cats['쇼핑'], d(5), '생활용품'),
            ('핸드폰 요금', Decimal('55000'), 'expense', cats['통신'], d(6), 'KT 요금제'),
            ('병원 진료비', Decimal('15000'), 'expense', cats['의료'], d(7), '감기'),
            ('넷플릭스', Decimal('13500'), 'expense', cats['여가'], d(8), '월 구독'),
            ('전기요금', Decimal('45000'), 'expense', cats['공과금'], d(9), ''),
            ('배달의민족', Decimal('23000'), 'expense', cats['식비'], d(10), '저녁 배달'),
            ('버스비', Decimal('1400'), 'expense', cats['교통'], d(11), ''),
            ('편의점', Decimal('8700'), 'expense', cats['식비'], d(12), ''),
        ]

        for title, amount, ttype, cat, date, note in transactions:
            Transaction.objects.create(
                title=title, amount=amount, transaction_type=ttype,
                category=cat, date=date, note=note
            )

        self.stdout.write(self.style.SUCCESS(f'샘플 데이터 생성 완료: 카테고리 {Category.objects.count()}개, 거래 {Transaction.objects.count()}개'))
