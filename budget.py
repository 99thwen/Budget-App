class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, destination_category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {destination_category.name}')
            destination_category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f'{self.name:*^30}\n'
        items = ''
        for entry in self.ledger:
            description = entry['description'][:23]
            amount = f"{entry['amount']:.2f}"[:7]
            items += f'{description:<23}{amount:>7}\n'
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    spent_amounts = []
    for category in categories:
        spent = sum(-item['amount'] for item in category.ledger if item['amount'] < 0)
        spent_amounts.append(spent)

    total_spent = sum(spent_amounts)
    percentages = [(amount / total_spent) * 100 // 10 * 10 for amount in spent_amounts]

    chart = 'Percentage spent by category\n'

    for i in range(100, -1, -10):
        chart += f'{i:>3}| '
        for percentage in percentages:
            chart += 'o  ' if percentage >= i else '   '
        chart += '\n'

    chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n'

    max_name_length = max(len(category.name) for category in categories)
    for i in range(max_name_length):
        chart += '     '
        for category in categories:
            chart += f'{category.name[i]}  ' if i < len(category.name) else '   '
        if i != max_name_length - 1:
            chart += '\n'

    return chart
