from datetime import date
from decimal import InvalidOperation
from pathlib import Path
import matplotlib.pyplot as plt
from database import init_db, add_expense, report

def main():
    init_db()
    while True:
        print('\n1. Add expense  2. Monthly report  3. Exit')
        choice = input('Choice: ')
        try:
            if choice == '1':
                add_expense(input('Date YYYY-MM-DD: ') or date.today().isoformat(), input('Category: '), input('Amount INR: '), input('Note: '))
                print('Saved')
            elif choice == '2':
                rows = report(input('Month YYYY-MM: '))
                if not rows:
                    print('No expenses found')
                    continue
                for category, amount in rows:
                    print(f'{category}: Rs {amount / 100:.2f}')
                print(f'Total: Rs {sum(r[1] for r in rows) / 100:.2f}')
                plt.bar([r[0] for r in rows], [r[1] / 100 for r in rows])
                plt.ylabel('INR')
                plt.tight_layout()
                plt.savefig(Path(__file__).with_name('report.png'))
                plt.close()
            elif choice == '3':
                break
            else:
                print('Invalid choice')
        except (ValueError, InvalidOperation) as error:
            print('Invalid input:', error)

if __name__ == '__main__':
    main()
