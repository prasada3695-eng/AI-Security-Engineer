from pathlib import Path
from statistics import mean
import requests
import matplotlib.pyplot as plt

def main():
    # DummyJSON supplies fictional users, not actual student test scores.
    response = requests.get('https://dummyjson.com/users', params={'limit': 10, 'select': 'id,firstName'}, timeout=30)
    response.raise_for_status()
    users = response.json()['users']
    # Demonstration scores are synthetic and reproducible.
    scores = [60 + (u['id'] * 7) % 41 for u in users]
    names = [u['firstName'] for u in users]
    average = mean(scores)
    print(f'Average score: {average:.2f}')
    plt.bar(names, scores)
    plt.axhline(average, linestyle='--', label=f'Average: {average:.2f}')
    plt.ylabel('Score out of 100')
    plt.title('Demo student scores')
    plt.ylim(0, 100)
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(Path(__file__).with_name('scores.png'))
    plt.close()

if __name__ == '__main__':
    main()
